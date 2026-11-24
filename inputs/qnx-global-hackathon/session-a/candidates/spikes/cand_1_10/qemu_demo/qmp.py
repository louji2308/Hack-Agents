import socket, json, time


class QMP:
    def __init__(s, path):
        s.sk = socket.socket(socket.AF_UNIX)
        for _ in range(100):
            try:
                s.sk.connect(path)
                break
            except OSError:
                time.sleep(0.1)
        s.f = s.sk.makefile('rw')
        s.f.readline()
        s.cmd('qmp_capabilities')

    def cmd(s, name, **args):
        s.f.write(json.dumps({'execute': name, 'arguments': args}) + '\n')
        s.f.flush()
        while True:
            r = json.loads(s.f.readline())
            if 'return' in r or 'error' in r:
                return r
