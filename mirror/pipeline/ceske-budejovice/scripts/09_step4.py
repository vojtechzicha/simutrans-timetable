"""The shared Step 4 audit (audit/step4_regional.py) on this sheet -> audit-step4.md. Its search for another pattern tries every set of 1-8 slots; with 20 and more departures in two hours that never ends,
so here a leg with more than 10 real departures in its window is only classed (EMPTY / MORE / FEWER), not searched.          python3 -X utf8 scripts/09_step4.py"""
import importlib.util, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(os.path.dirname(ROOT), 'audit', 'step4_regional.py')
s = importlib.util.spec_from_file_location('step4', A); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); real = m.search
m.search = lambda D, W: real(D, W) if sum(W[0] <= d < W[1] for d in D) <= 10 else None
src = open(A, encoding='utf-8').read().split("if __name__ == '__main__':")[1]
sys.argv = [A, os.path.basename(ROOT), '--md', os.path.join(ROOT, 'audit-step4.md')]
exec(compile('if True:' + src, A, 'exec'), m.__dict__)
