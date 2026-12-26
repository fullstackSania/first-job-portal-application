"use client";
import {
  Cell,
  Legend,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
} from "recharts";

export type Slice = { name: string; value: number };

const COLORS = ["#2f6bff", "#7b61ff", "#6ea8ff", "#b9a8ff", "#0b3fae", "#22c1c3", "#f59e0b"];

export default function PieCard({
  title,
  data,
}: {
  title: string;
  data: Slice[];
}) {
  const total = data.reduce((s, d) => s + d.value, 0);

  return (
    <div className="rounded-2xl border border-ink/10 bg-white p-6 shadow-sm">
      <h3 className="font-semibold">{title}</h3>
      {total === 0 ? (
        <p className="mt-10 text-center text-sm text-ink/50">No data yet</p>
      ) : (
        <div className="relative mt-2 h-64">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={data}
                dataKey="value"
                nameKey="name"
                innerRadius={55}
                outerRadius={85}
                paddingAngle={3}
                stroke="none"
              >
                {data.map((_, i) => (
                  <Cell key={i} fill={COLORS[i % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
              <Legend verticalAlign="bottom" iconType="circle" />
            </PieChart>
          </ResponsiveContainer>
          <div className="pointer-events-none absolute left-1/2 top-[38%] -translate-x-1/2 -translate-y-1/2 text-center">
            <div className="text-2xl font-bold">{total}</div>
            <div className="text-xs text-ink/50">Total</div>
          </div>
        </div>
      )}
    </div>
  );
}