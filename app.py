from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dream_layer_backend.compute_traces import ComputeTracer
import csv
import time
import os

app = Flask(__name__)
CORS(app)

tracer = ComputeTracer()
last_trace = None
trace_history = []

# --- Run Compute ---
@app.route("/run-compute", methods=["POST"])
def run_compute():
    global last_trace, trace_history
    try:
        data = request.json or {}
        runs = data.get("runs", 1)
        results = []

        for i in range(runs):
            tracer.start_run()
            
            result = {"message": f"Processing run {i+1}", "input": data}

            
            run_info = tracer.end_run(gpu_name="A6000")
            last_trace = run_info
            trace_history.append(run_info)

            results.append({
                "run": i+1,
                "trace": run_info,
                "result": result
            })

            time.sleep(0.1)

        
        csv_path = os.path.join(os.getcwd(), "trace_results.csv")
        with open(csv_path, "w", newline="") as csvfile:
            fieldnames = ["run", "gpu", "time", "vram_peak"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for idx, trace in enumerate(trace_history, 1):
                writer.writerow({
                    "run": idx,
                    "gpu": trace["gpu"],
                    "time": trace["time"],
                    "vram_peak": trace["vram_peak"]
                })

        return jsonify({
            "status": "success",
            "results": results,
            "message": f"{runs} runs completed. Trace CSV updated."
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# --- Get Last Trace ---
@app.route("/last-trace", methods=["GET"])
def get_last_trace():
    if last_trace:
        return jsonify({"status": "success", "last_trace": last_trace})
    return jsonify({"status": "error", "message": "No trace available yet"})

# --- Serve Dashboard ---
@app.route("/dashboard")
def dashboard():
    
    return send_from_directory("frontend", "dashboard.html")

if __name__ == "__main__":
    print("Starting server on port 5007...")
    app.run(debug=True, host="0.0.0.0", port=5007)
