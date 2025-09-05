import React, { useEffect, useState } from "react";
import ComputeTracesCard from "./ComputeTracesCard";

interface ComputeTrace {
  gpu_name: string;
  total_time: number;
  memory_usage: number;
  timestamp: string;
}

const ComputeTracesPage: React.FC = () => {
  const [traces, setTraces] = useState<ComputeTrace[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchTraces = async () => {
    setLoading(true);
    try {
      const response = await fetch("http://localhost:5007/api/latest-trace");
      const data = await response.json();
      if (!data.error) {
        setTraces([data]); 
      }
    } catch (err) {
      console.error("Failed to fetch traces:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTraces();
  }, []);

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Compute Traces</h2>
      {loading ? (
        <p>Loading...</p>
      ) : traces.length === 0 ? (
        <p>No traces available</p>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {traces.map((trace, index) => (
            <ComputeTracesCard key={index} trace={trace} />
          ))}
        </div>
      )}
    </div>
  );
};

export default ComputeTracesPage;
