
import { useState } from "react";
import { Link } from "react-router-dom";
import { Plus, Users } from "lucide-react";

import PageHeader from "../components/common/PageHeader";
import { mockGroups } from "../data/mockData";

export default function Groups() {
  const [groups, setGroups] = useState(mockGroups);
  const [showForm, setShowForm] = useState(false);
  const [groupName, setGroupName] = useState("");

  function handleCreateGroup(event) {
    event.preventDefault();

    if (!groupName.trim()) return;

    const newGroup = {
      id: Date.now(),
      name: groupName.trim(),
      members: 1,
      totalExpenses: 0,
    };

    setGroups((previous) => [...previous, newGroup]);
    setGroupName("");
    setShowForm(false);
  }

  return (
    <>
      <PageHeader
        title="My Groups"
        description="Create groups and manage shared expenses"
        action={
          <button
            onClick={() => setShowForm(!showForm)}
            className="flex items-center gap-2 rounded-lg bg-primary-600 px-4 py-2 text-sm font-medium text-white"
          >
            <Plus size={18} />
            Create Group
          </button>
        }
      />

      {showForm && (
        <form
          onSubmit={handleCreateGroup}
          className="mb-6 rounded-xl border bg-white p-5"
        >
          <label className="mb-2 block text-sm font-medium">
            Group name
          </label>

          <input
            value={groupName}
            onChange={(event) => setGroupName(event.target.value)}
            placeholder="Example: Weekend Trip"
            className="w-full rounded-lg border px-3 py-2 outline-none focus:border-primary-500"
            minLength={2}
            maxLength={100}
            required
          />

          <div className="mt-4 flex gap-3">
            <button className="rounded-lg bg-primary-600 px-4 py-2 text-white">
              Save Group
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

      <div className="grid gap-5 sm:grid-cols-2 xl:grid-cols-3">
        {groups.map((group) => (
          <Link
            to={`/groups/${group.id}`}
            key={group.id}
            className="rounded-xl border bg-white p-5 shadow-sm hover:border-primary-500"
          >
            <div className="flex items-center justify-between">
              <div className="rounded-lg bg-primary-50 p-3 text-primary-600">
                <Users size={22} />
              </div>
              <span className="text-xs text-gray-500">
                Group #{group.id}
              </span>
            </div>

            <h2 className="mt-4 font-semibold text-gray-900">
              {group.name}
            </h2>

            <p className="mt-2 text-sm text-gray-500">
              {group.members} members
            </p>

            <p className="mt-4 text-sm font-medium text-gray-700">
              Total expenses: ₹{group.totalExpenses.toLocaleString("en-IN")}
            </p>
          </Link>
        ))}
      </div>
    </>
  );
}
