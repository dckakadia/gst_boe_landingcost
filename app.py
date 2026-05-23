import os
from flask import Flask, render_template

app = Flask(__name__)
app.secret_key = os.environ.get('PORTAL_SECRET', 'gw-portal-s3cr3t-k3y-2026')
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'output'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# Register Blueprints
from blueprints.gst_reconciliation import gst_bp
from blueprints.boe_calculator import boe_bp
from blueprints.landing_cost import landing_bp

app.register_blueprint(gst_bp)
app.register_blueprint(boe_bp)
app.register_blueprint(landing_bp)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
