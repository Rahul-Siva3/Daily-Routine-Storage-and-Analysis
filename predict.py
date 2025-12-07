import sys
import json
import numpy as np
import joblib
import traceback

try:
    print("✅ Python script started", file=sys.stderr)

    # Load trained model
    model = joblib.load("trained_model.pkl")
    print("✅ Model loaded", file=sys.stderr)

    # Read stdin from server
    input_json = sys.stdin.read()
    print("📥 Raw input JSON:", input_json, file=sys.stderr)

    # Parse JSON
    try:
        data = json.loads(input_json)
        print("✅ JSON parsed", file=sys.stderr)
    except Exception as e:
        print("❌ JSON Parsing Error:", e, file=sys.stderr)
        raise

    # Extract features in correct order
    features = [
        int(data['wakeMinutes']),
        int(data['bath']),
        int(data['prayerMorning']),
        int(data['breakfast']),
        int(data['dayType']),
        float(data['studyBeforeLunch']) * 60,
        float(data['studyAfterLunch']) * 60,
        float(data['exerciseDuration']) * 60,
        int(data['snacks']),
        float(data['studyAfterSnack']) * 60,
        int(data['prayerEvening']),
        int(data['dinner']),
        int(data['sleepMinutes']),
        float(data['socialMedia']) * 60,
        int(data['talkedWithParents']),
        float(data['totalStudyMinutes'])
    ]

    # Predict
    input_array = np.array(features).reshape(1, -1)
    prediction = model.predict(input_array)[0]

    # Label map for 3-class system
    label_map = {
        0: "Needs Improvement😢",
        1: "Satisfactory😊",
        2: "Extra Ordinary😎"
    }

    # Final output to server
    print(label_map[prediction])

except Exception as e:
    print("❌ ERROR:", str(e), file=sys.stderr)
    traceback.print_exc(file=sys.stderr)
