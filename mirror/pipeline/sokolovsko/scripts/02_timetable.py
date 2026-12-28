"""The Karlovarský timetable reader on this sheet (registers/KVK/reader.py has every rule).    python3 -I -X utf8 scripts/02_timetable.py"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['KVK_SHEET'] = ROOT
runpy.run_path(os.path.join(os.path.dirname(ROOT), 'registers', 'KVK', 'reader.py'), run_name='__main__')
