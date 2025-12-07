const express = require('express');
const app = express();
const mysql = require('mysql2');
const { spawn } = require('child_process');
const cors = require('cors');
const PORT = 3000;

app.use(cors());
app.use(express.json());

// ✅ MySQL DB connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: 'Rahul@2005',           // ✅ Your MySQL password
  database: 'Daily_routine'         // ✅ Your MySQL database
});

db.connect((err) => {
  if (err) throw err;
  console.log("✅ Connected to MySQL Database");
});

// ✅ Handle form data and predict
app.post('/predict', (req, res) => {
  const inputData = req.body;

  // Spawn Python script
  const python = spawn('python', ['predict.py']);
  let prediction = '';

  // Send input as JSON to Python
  python.stdin.write(JSON.stringify(inputData));
  python.stdin.end();

  // Collect prediction result from Python
  python.stdout.on('data', (data) => {
    prediction += data.toString();
  });

  // Capture Python errors
  python.stderr.on('data', (data) => {
    console.error("❌ Python Error:\n" + data.toString());
  });

  // If Python fails to start
  python.on('error', (err) => {
    console.error("❌ Failed to start Python:", err);
    return res.status(500).send("Python execution failed");
  });

  // When Python script is done
  python.on('close', (code) => {
    const predictedLabel = prediction.trim();

    // Log inputs and output
    console.log("📩 Input Received:", inputData);
    console.log("🎯 Predicted Label:", predictedLabel);

    const query = `
      INSERT INTO habit_logs_3class (
        wake_minutes, bath, prayer_morning, breakfast, day_type,
        study_before_lunch, study_after_lunch, exercise_duration, snacks,
        study_after_snack, prayer_evening, dinner, sleep_minutes,
        social_media, talked_with_parents, total_study_minutes, predicted_label
      ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `;

    const values = [
      inputData.wakeMinutes,
      inputData.bath,
      inputData.prayerMorning,
      inputData.breakfast,
      inputData.dayType,
      inputData.studyBeforeLunch,
      inputData.studyAfterLunch,
      inputData.exerciseDuration,
      inputData.snacks,
      inputData.studyAfterSnack,
      inputData.prayerEvening,
      inputData.dinner,
      inputData.sleepMinutes,
      inputData.socialMedia,
      inputData.talkedWithParents,
      inputData.totalStudyMinutes,
      predictedLabel
    ];

    // Insert into database
    db.query(query, values, (err, result) => {
      if (err) {
        console.error("❌ MySQL Error:", err);
        return res.status(500).send("Database error");
      }

      // Send result to frontend
      res.json({ predictedLabel });
    });
  });
});

// ✅ Start the server
app.listen(PORT, () => {
  console.log(`🚀 Server is running at http://localhost:${PORT}`);
});
