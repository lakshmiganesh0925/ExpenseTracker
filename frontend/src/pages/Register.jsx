
import { Link } from "react-router-dom";

export default function Register() {
  function handleSubmit(event) {
    event.preventDefault();
    alert("Registration API integration will be added in Step 10.");
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-50 px-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-md rounded-2xl border bg-white p-8 shadow-sm"
      >
        <h1 className="text-2xl font-bold text-gray-900">
          Create your account
        </h1>
        <p className="mt-2 text-sm text-gray-500">
          Start managing shared expenses with your group.
        </p>

        <label className="mt-6 block text-sm font-medium">Full name</label>
        <input
          required
          minLength={2}
          maxLength={100}
          className="mt-2 w-full rounded-lg border px-3 py-3"
          placeholder="Your name"
        />

        <label className="mt-4 block text-sm font-medium">Email</label>
        <input
          type="email"
          required
          className="mt-2 w-full rounded-lg border px-3 py-3"
          placeholder="you@example.com"
        />

        <label className="mt-4 block text-sm font-medium">Password</label>
        <input
          type="password"
          minLength={8}
          required
          className="mt-2 w-full rounded-lg border px-3 py-3"
          placeholder="At least 8 characters"
        />

        <button className="mt-6 w-full rounded-lg bg-primary-600 py-3 font-medium text-white hover:bg-primary-700">
          Create Account
        </button>

        <p className="mt-5 text-center text-sm text-gray-500">
          Already have an account?{" "}
          <Link to="/login" className="font-medium text-primary-600">
            Login
          </Link>
        </p>
      </form>
    </div>
  );
}
