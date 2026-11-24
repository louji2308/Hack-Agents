#!/usr/bin/env python3
"""QEMU-level demo: patched hw/char/serial.c, tiny real-mode guest probing a 16550, faults injected
at run time via QMP qom-set; prints guest-observed register reads before/after. NOT a QNX guest.
Record fields (guest->isa-debugcon 0xE9): LSR, SCR(0xA5 written), LOOP_RBR(0x55 sent, FF=no data), IIR, LSR2."""
import subprocess, os, sys, time, json, hashlib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qmp import QMP

Q = os.environ.get('QEMU', '/tmp/qemu/build/qemu-system-x86_64')
HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, '..', 'guest', 'probe.bin')
OUT = '/tmp/cand110_dbg.bin'
SOCK = '/tmp/cand110_qmp.sock'
PATH = '/machine/peripheral/ser0/serial'
FAULTS = [
    ('lsr_thre_stuck0', {'fi-lsr-clr': 0x20}),
    ('lsr_temt_stuck1', {'fi-lsr-or': 0x40}),
    ('lsr_dr_stuck1', {'fi-lsr-or': 0x01}),
    ('lsr_oe_stuck1', {'fi-lsr-or': 0x02}),
    ('scr_bit3_stuck1', {'fi-scr-mask': 0x08, 'fi-scr-val': 0x08}),
    ('loop_break', {'fi-loop-break': True}),
    ('rx_xor_0x10', {'fi-rx-xor': 0x10}),
    ('tx_xor_0x04', {'fi-tx-xor': 0x04}),
    ('iir_fifo_bits_clr', {'fi-iir-clr': 0xC0}),
    ('tx_stall', {'fi-tx-stall': True}),
]


def recs(path):
    d = open(path, 'rb').read()
    n = len(d) // 6
    return [tuple(d[i * 6 + 1:i * 6 + 6]) for i in range(n)]


def run_one(props, pre=0.8, post=0.8):
    for p in (OUT, SOCK):
        try:
            os.unlink(p)
        except FileNotFoundError:
            pass
    proc = subprocess.Popen(
        [Q, '-M', 'pc', '-accel', 'tcg', '-display', 'none', '-nodefaults', '-no-reboot',
         '-chardev', 'null,id=c0', '-device', 'isa-serial,chardev=c0,id=ser0,iobase=0x3f8,irq=4',
         '-chardev', f'file,id=dbg,path={OUT}', '-device', 'isa-debugcon,chardev=dbg',
         '-drive', f'format=raw,file={BIN},if=floppy', '-qmp', f'unix:{SOCK},server=on,wait=off'],
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    q = QMP(SOCK)
    time.sleep(pre)
    before = recs(OUT)
    n0 = len(before)
    resp = [q.cmd('qom-set', path=PATH, property=k, value=v) for k, v in props.items()]
    time.sleep(post)
    after = recs(OUT)[n0 + 2:]
    hit = q.cmd('qom-get', path=PATH, property='fi-hit-cnt').get('return')
    for k, v in props.items():
        resp.append(q.cmd('qom-set', path=PATH, property=k, value=False if isinstance(v, bool) else 0))
    time.sleep(0.5)
    allr = recs(OUT)
    healed = allr[-3:]
    q.cmd('quit')
    proc.wait(timeout=10)
    return before, after, healed, hit, resp


if __name__ == '__main__':
    res = {}
    for name, props in [('baseline_no_fault', {})] + FAULTS:
        b, a, h, hit, resp = run_one(props)
        cb, ca = collections.Counter(b), collections.Counter(a)
        res[name] = dict(n_before=len(b), n_after=len(a), before=sorted(cb.items())[:3], after=sorted(ca.items())[:3],
                         changed=(set(cb) != set(ca)) if props else None,
                         healed_equals_before=(set(h) <= set(cb)) if props else None,
                         fi_hit_cnt=hit, qmp_errors=[r for r in resp if 'error' in r])
        print(name, json.dumps(res[name]), flush=True)
    sig = {k: (v['before'], v['after'], v['changed']) for k, v in res.items()}
    print('RESULT_SHA256', hashlib.sha256(json.dumps(sig, sort_keys=True).encode()).hexdigest())
    json.dump(res, open(os.path.join(HERE, 'demo_result.json'), 'w'), indent=1)
