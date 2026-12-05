
import { useParams, Link } from "react-router-dom";
import { Plus, ArrowLeft } from "lucide-react";

import PageHeader from "../components/common/PageHeader";
import { mockGroups, mockExpenses } from "../data/mockData";

export default function GroupDetails() {
  const { groupId } = useParams();

  const group = mockGroups.find(
    (item) => item.id === Number(groupId)
  );

  if (!group) {
    return (
      <div className="rounded-xl border bg-white p-8">
        <h2 className="text-lg font-semibold">Group not found</h2>
        <Link to="/groups" className="mt-3 inline-block text-primary-600">
          Back to groups
        </Link>
      </div>
    );
  }

  const expenses = mockExpenses.filter(
    (expense) => expense.group === group.name
  );

  return (
    <>
      <Link
        to="/groups"
        className="mb-5 inline-flex items-center gap-2 text-sm text-gray-500 hover:text-primary-600"
      >
        <ArrowLeft size={16} />
        Back to groups
      </Link>

      <PageHeader
        title={group.name}
        description={`${group.members} members · Group expenses`}
        action={
          <Link
            to="/expenses"
            className="flex items-center gap-2 rounded-lg bg-primary-600 px-4 py-2 text-sm text-white"
          >
            <Plus size={18} />
            Add Expense
          </Link>
        }
      />

      <section className="rounded-xl border bg-white p-5">
        <h2 className="mb-4 font-semibold">Group Expenses</h2>

        {expenses.length === 0 ? (
          <p className="text-sm text-gray-500">
            No expenses have been added to this group.
          </p>
        ) : (
          <div className="space-y-4">
            {expenses.map((expense) => (
              <div
                key={expense.id}
                className="flex flex-wrap justify-between gap-3 border-b pb-4 last:border-0"
              >
                <div>
                  <p className="font-medium">{expense.description}</p>
                  <p className="mt-1 text-xs text-gray-500">
                    Paid by {expense.paidBy} · {expense.date}
                  </p>
                </div>

                <p className="font-semibold">
                  ₹{expense.amount.toLocaleString("en-IN")}
                </p>
              </div>
            ))}
          </div>
        )}
      </section>
    </>
  );
}
