
import PageHeader from "../components/common/PageHeader";
import { mockSettlements } from "../data/mockData";

export default function Settlements() {
  return (
    <>
      <PageHeader
        title="Settlements"
        description="Track payments between group members"
      />

      <section className="overflow-hidden rounded-xl border bg-white">
        <div className="border-b p-5">
          <h2 className="font-semibold">Payment History</h2>
        </div>

        {mockSettlements.length === 0 ? (
          <p className="p-5 text-sm text-gray-500">
            No settlements recorded yet.
          </p>
        ) : (
          <div className="divide-y">
            {mockSettlements.map((settlement) => (
              <div
                key={settlement.id}
                className="flex flex-wrap items-center justify-between gap-3 p-5"
              >
                <div>
                  <p className="font-medium">
                    {settlement.paidBy} paid {settlement.receivedBy}
                  </p>
                  <p className="mt-1 text-xs text-gray-500">
                    {settlement.date}
                  </p>
                </div>

                <p className="font-semibold text-green-600">
                  ₹{settlement.amount.toLocaleString("en-IN")}
                </p>
              </div>
            ))}
          </div>
        )}
      </section>
    </>
  );
}
