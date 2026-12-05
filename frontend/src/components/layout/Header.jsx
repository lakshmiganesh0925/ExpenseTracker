
import { Menu, Bell, UserCircle } from "lucide-react";

export default function Header({ onMenuClick }) {
  return (
    <header className="flex h-16 items-center justify-between border-b bg-white px-4 sm:px-6">
      <button
        onClick={onMenuClick}
        className="rounded-lg p-2 hover:bg-gray-100 lg:hidden"
        aria-label="Open menu"
      >
        <Menu size={22} />
      </button>

      <div className="hidden text-sm text-gray-500 sm:block">
        Manage your shared expenses easily
      </div>

      <div className="ml-auto flex items-center gap-4">
        <button aria-label="Notifications" className="text-gray-600">
          <Bell size={20} />
        </button>

        <div className="flex items-center gap-2">
          <UserCircle size={26} className="text-primary-600" />
          <span className="hidden text-sm font-medium sm:block">
            Ganesh Reddy
          </span>
        </div>
      </div>
    </header>
  );
}
