import React from "react";

interface ComputeTrace {
  gpu_name: string;
  total_time: number;
  memory_usage: number;
  timestamp: string;
}

interface ComputeTracesCardProps {
  trace: ComputeTrace;
}

const ComputeTracesCard: React.FC<ComputeTracesCardProps> = ({ trace }) => {
  return (
    <div className="border rounded-lg p-4 shadow-md bg-white">
      <h3 className="text-lg font-semibold mb-2">GPU: {trace.gpu_name}</h3>
      <p>Total Time: {trace.total_time.toFixed(2)} sec</p>
      <p>Memory Usage: {trace.memory_usage.toFixed(2)} MB</p>
      <p>Timestamp: {trace.timestamp}</p>
    </div>
  );
};

export default ComputeTracesCard;
