from flask import Flask, render_template, request, jsonify


app = Flask(__name__)

# Home route
@app.route('/')
def home():
    """View for the home page."""
    return render_template('home.html')


# Get material data API
@app.route('/api/material/<string:material_name>', methods=['GET'])
def get_material_data(material_name):
    """
    API endpoint to get data for a specific material.
    """
    try:
        # Replace this with actual SQLAlchemy ORM call
        material = Material.query.filter_by(name=material_name).first()
        if not material:
            return jsonify({"error": "Material not found"}), 404

        data = {
            "name": material.name,
            "designation": material.designation,
            "composition": material.composition,
            "mechanical_properties": {
                "yield_strength_mpa": material.yield_strength,
                "uts_mpa": material.uts,
                "elongation_percent": material.elongation,
                "hardness_hb": material.hardness_hb,
            },
            "durability": {
                "fatigue_limit_mpa": material.fatigue_limit,
            },
            "plots": {
                "stress_strain": material.stress_strain_data,
                "sn_curve": material.sn_curve_data,
            }
        }
        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Predict material API
@app.route('/api/predict', methods=['POST'])
def predict_material():
    """
    API endpoint to predict properties for a new material composition.
    """
    if request.method == 'POST':
        composition = request.form.get('composition')  # Expecting a JSON string or raw text
        if not composition:
            return jsonify({"error": "No composition provided"}), 400

        # Call AI prediction function
        predicted_data = predict_properties_from_composition(composition)
        return jsonify(predicted_data)

    return jsonify({"error": "Invalid request method"}), 400


# Page routes
@app.route('/careers')
def careers():
    return render_template('careers.html')


@app.route('/thermosolver')
def thermosolver():
    return render_template('thermosolver.html')


@app.route('/stressmaster')
def stressmaster():
    return render_template('stress master.html')


@app.route('/about-us')
def about_us():
    return render_template('about_us.html')


@app.route('/product')
def product():
    return render_template('product.html')


@app.route('/mechai')
def mechai():
    return render_template('mech-ai.html')


@app.route('/fluid-flow')
def fluid_flow():
    return render_template('fluid_flow_ai.html')


@app.route('/design-master')
def design_master():
    return render_template('design_master.html')


@app.route('/manufacturing-twin')
def manufactring_twin():
    return render_template('manufactaring_ai.html')


@app.route('/robopilot-ai')
def robopilot_ai():
    return render_template('robopilot_ai.html')


@app.route('/mat-si')
def mat_si():
    return render_template('mat_si.html')


if __name__ == '__main__':
    app.run(debug=True)

