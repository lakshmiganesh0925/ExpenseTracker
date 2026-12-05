
export const mockUser = {
  id: 1,
  name: "Ganesh Reddy",
  email: "ganesh@example.com",
};

export const mockGroups = [
  {
    id: 1,
    name: "Goa Trip",
    members: 4,
    totalExpenses: 12500,
  },
  {
    id: 2,
    name: "Flat Expenses",
    members: 3,
    totalExpenses: 8500,
  },
  {
    id: 3,
    name: "Office Team",
    members: 5,
    totalExpenses: 6200,
  },
];

export const mockExpenses = [
  {
    id: 1,
    description: "Hotel Booking",
    group: "Goa Trip",
    paidBy: "Ganesh",
    amount: 5000,
    date: "2026-12-02",
  },
  {
    id: 2,
    description: "Restaurant Bill",
    group: "Goa Trip",
    paidBy: "Rahul",
    amount: 2500,
    date: "2026-12-03",
  },
  {
    id: 3,
    description: "Groceries",
    group: "Flat Expenses",
    paidBy: "Ganesh",
    amount: 1500,
    date: "2026-12-04",
  },
];

export const mockBalances = [
  {
    id: 1,
    name: "Ganesh",
    amount: 3500,
  },
  {
    id: 2,
    name: "Rahul",
    amount: -1500,
  },
  {
    id: 3,
    name: "Priya",
    amount: -2000,
  },
];

export const mockSettlements = [
  {
    id: 1,
    paidBy: "Rahul",
    receivedBy: "Ganesh",
    amount: 1000,
    date: "2026-12-03",
  },
];
