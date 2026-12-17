import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))
os.environ.setdefault('DATABASE_URL','sqlite:////tmp/tradelab.db')
from app.main import app
app.root_path='/api'
