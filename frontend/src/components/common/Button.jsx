
import { Link } from "react-router-dom";
import { ArrowRight, Plus } from "lucide-react";

import SummaryCard from "../components/dashboard/SummaryCard";
import PageHeader from "../components/common/PageHeader";

import {
  mockGroups,
  mockExpenses,
} from "../data/mockData";

export default function Dashboard() {
  return (
    <>
      <PageHeader
        title="Dashboard"
        description="Overview of your shared expenses"
        action={
          <Link
            to="/groups"
            className="flex items-center justify-center gap-2 rounded-lg bg-primary-600 px-4 py-2 text-sm font-medium text-white hover:bg-primary-700"
          >
            <Plus size={18} />
            Create Group
          </Link>
        }
      />

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <SummaryCard
          title="Total Expenses"
          amount="₹27,200"
          description="Across all groups"
          color="blue"
        />

        <SummaryCard
          title="You Owe"
          amount="₹1,500"
          description="Amount to pay"
          color="red"
        />

        <SummaryCard
          title="You Are Owed"
          amount="₹3,500"
          description="Amount to receive"
          color="green"
        />

        <SummaryCard
          title="Your Groups"
          amount={mockGroups.length}
          description="Active groups"
          color="blue"
        />
      </div>

      <div className="mt-8 grid gap-6 lg:grid-cols-2">
        <section className="rounded-xl border bg-white p-5 shadow-sm">
          <div className="mb-4 flex items-center justify-between">
            <h2 className="font-semibold text-gray-900">
              Your Groups
            </h2>
            <Link to="/groups" className="text-sm text-primary-600">
              View all
            </Link>
          </div>

          <div className="space-y-4">
            {mockGroups.map((group) => (
              <Link
                key={group.id}
                to={`/groups/${group.id}`}
                className="flex items-center justify-between rounded-lg border p-4 hover:bg-gray-50"
              >
                <div>
                  <p className="font-medium text-gray-800">
                    {group.name}
                  </p>
                  <p className="mt-1 text-xs text-gray-500">
                    {group.members} members
                  </p>
                </div>
                <ArrowRight size={18} className="text-gray-400" />
              </Link>
            ))}
          </div>
        </section>

        <section className="rounded-xl border bg-white p-5 shadow-sm">
          <h2 className="mb-4 font-semibold text-gray-900">
            Recent Expenses
          </h2>

          <div className="space-y-4">
            {mockExpenses.map((expense) => (
              <div
                key={expense.id}
                className="flex items-center justify-between border-b pb-4 last:border-0"
              >
                <div>
                  <p className="font-medium text-gray-800">
                    {expense.description}
                  </p>
                  <p className="mt-1 text-xs text-gray-500">
                    {expense.group} · Paid by {expense.paidBy}
                  </p>
                </div>

                <p className="font-semibold text-gray-900">
                  ₹{expense.amount.toLocaleString("en-IN")}
                </p>
              </div>
            ))}
          </div>
        </section>
      </div>
    </>
  );
}
