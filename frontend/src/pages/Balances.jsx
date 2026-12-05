
import PageHeader from "../components/common/PageHeader";
import { mockBalances } from "../data/mockData";

export default function Balances() {
  const totalOwed = mockBalances
    .filter((item) => item.amount < 0)
    .reduce((sum, item) => sum + Math.abs(item.amount), 0);

  const totalToReceive = mockBalances
    .filter((item) => item.amount > 0)
    .reduce((sum, item) => sum + item.amount, 0);

  return (
    <>
      <PageHeader
        title="Balances"
        description="See who owes whom"
      />

      <div className="mb-6 grid gap-4 sm:grid-cols-2">
        <div className="rounded-xl border bg-white p-5">
          <p className="text-sm text-gray-500">Total you owe (sample)</p>
          <h2 className="mt-2 text-2xl font-bold text-red-600">
            ₹{totalOwed.toLocaleString("en-IN")}
          </h2>
        </div>

        <div className="rounded-xl border bg-white p-5">
          <p className="text-sm text-gray-500">Total to receive (sample)</p>
          <h2 className="mt-2 text-2xl font-bold text-green-600">
            ₹{totalToReceive.toLocaleString("en-IN")}
          </h2>
        </div>
      </div>

      <section className="rounded-xl border bg-white p-5">
        <h2 className="mb-4 font-semibold">Member Balances</h2>

        <div className="space-y-4">
          {mockBalances.map((member) => (
            <div
              key={member.id}
              className="flex items-center justify-between border-b pb-4 last:border-0"
            >
              <div>
                <p className="font-medium">{member.name}</p>
                <p className="mt-1 text-xs text-gray-500">
                  {member.amount > 0
                    ? "Should receive"
                    : member.amount < 0
                      ? "Needs to pay"
                      : "Settled"}
                </p>
              </div>

              <p
                className={`font-semibold ${
                  member.amount > 0
                    ? "text-green-600"
                    : member.amount < 0
                      ? "text-red-600"
                      : "text-gray-600"
                }`}
              >
                {member.amount > 0 ? "+" : ""}
                ₹{Math.abs(member.amount).toLocaleString("en-IN")}
              </p>
            </div>
          ))}
        </div>
      </section>
    </>
  );
}
