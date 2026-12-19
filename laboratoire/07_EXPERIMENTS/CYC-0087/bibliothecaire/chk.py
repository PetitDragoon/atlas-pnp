import sys, time, itertools
sys.argv=['x']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import faces, global as g
