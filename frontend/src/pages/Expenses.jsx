
import { useState } from "react";
import PageHeader from "../components/common/PageHeader";
import { mockExpenses, mockGroups } from "../data/mockData";

export default function Expenses() {
  const [expenses, setExpenses] = useState(mockExpenses);
  const [showForm, setShowForm] = useState(false);

  const [form, setForm] = useState({
    description: "",
    group: String(mockGroups[0]?.id ?? ""),
    amount: "",
    paidBy: "Ganesh",
  });

  function handleSubmit(event) {
    event.preventDefault();

    const group = mockGroups.find(
      (item) => item.id === Number(form.group)
    );

    if (!group || Number(form.amount) <= 0) return;

    setExpenses((previous) => [
      {
        id: Date.now(),
        description: form.description,
        group: group.name,
        paidBy: form.paidBy,
        amount: Number(form.amount),
        date: new Date().toISOString().slice(0, 10),
      },
      ...previous,
    ]);

    setForm({
      description: "",
      group: String(mockGroups[0]?.id ?? ""),
      amount: "",
      paidBy: "Ganesh",
    });

    setShowForm(false);
  }

  return (
    <>
      <PageHeader
        title="Expenses"
        description="View and manage your shared expenses"
        action={
          <button
            onClick={() => setShowForm(!showForm)}
            className="rounded-lg bg-primary-600 px-4 py-2 text-sm font-medium text-white"
          >
            Add Expense
          </button>
        }
      />

      {showForm && (
        <form
          onSubmit={handleSubmit}
          className="mb-6 grid gap-4 rounded-xl border bg-white p-5 sm:grid-cols-2"
        >
          <div>
            <label className="mb-1 block text-sm font-medium">
              Description
            </label>
            <input
              required
              minLength={2}
              value={form.description}
              onChange={(e) =>
                setForm({ ...form, description: e.target.value })
              }
              className="w-full rounded-lg border px-3 py-2"
              placeholder="Restaurant bill"
            />
          </div>

          <div>
            <label className="mb-1 block text-sm font-medium">
              Group
            </label>
            <select
              value={form.group}
              onChange={(e) =>
                setForm({ ...form, group: e.target.value })
              }
              className="w-full rounded-lg border px-3 py-2"
            >
              {mockGroups.map((group) => (
                <option key={group.id} value={group.id}>
                  {group.name}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="mb-1 block text-sm font-medium">
              Amount (₹)
            </label>
            <input
              required
              type="number"
              min="0.01"
              step="0.01"
              value={form.amount}
              onChange={(e) =>
                setForm({ ...form, amount: e.target.value })
              }
              className="w-full rounded-lg border px-3 py-2"
              placeholder="1200"
            />
          </div>

          <div>
            <label className="mb-1 block text-sm font-medium">
              Paid by
            </label>
            <input
              required
              value={form.paidBy}
              onChange={(e) =>
                setForm({ ...form, paidBy: e.target.value })
              }
              className="w-full rounded-lg border px-3 py-2"
            />
          </div>

          <div className="flex gap-3 sm:col-span-2">
            <button className="rounded-lg bg-primary-600 px-4 py-2 text-white">
              Save Expense
            </button>
            <button
              type="button"
              onClick={() => setShowForm(false)}
              className="rounded-lg border px-4 py-2"
            >
              Cancel
            </button>
          </div>
        </form>
      )}

      <section className="overflow-hidden rounded-xl border bg-white">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-gray-50 text-gray-500">
              <tr>
                <th className="p-4">Description</th>
                <th className="p-4">Group</th>
                <th className="p-4">Paid by</th>
                <th className="p-4">Date</th>
                <th className="p-4 text-right">Amount</th>
              </tr>
            </thead>

            <tbody>
              {expenses.map((expense) => (
                <tr key={expense.id} className="border-t">
                  <td className="p-4 font-medium">
                    {expense.description}
                  </td>
                  <td className="p-4">{expense.group}</td>
                  <td className="p-4">{expense.paidBy}</td>
                  <td className="p-4">{expense.date}</td>
                  <td className="p-4 text-right font-semibold">
                    ₹{expense.amount.toLocaleString("en-IN")}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </>
  );
}
