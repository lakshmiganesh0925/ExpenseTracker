
export default function SummaryCard({
  title,
  amount,
  description,
  color = "blue",
}) {
  const colors = {
    blue: "bg-blue-50 text-blue-700",
    green: "bg-green-50 text-green-700",
    red: "bg-red-50 text-red-700",
  };

  return (
    <div className="rounded-xl border bg-white p-5 shadow-sm">
      <p className="text-sm font-medium text-gray-500">{title}</p>

      <h2 className="mt-3 text-2xl font-bold text-gray-900">
        {amount}
      </h2>

      <p className={`mt-3 inline-block rounded-full px-3 py-1 text-xs ${colors[color]}`}>
        {description}
      </p>
    </div>
  );
}
