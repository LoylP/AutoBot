"use client";

import { useState, useEffect } from "react";

export default function EmailRequests() {
  const [requests, setRequests] = useState<any[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchRequests = async () => {
      try {
        const response = await fetch("http://10.102.196.135:8000/get_mail", {
          method: "GET",
          headers: {
            "Content-Type": "application/json",
          },
        });

        if (!response.ok) {
          throw new Error("Failed to fetch email requests");
        }

        const data = await response.json();
        setRequests(data);
        setLoading(false);
      } catch (err) {
        console.error("Error fetching requests:", err);
        setError("Không thể tải danh sách yêu cầu");
        setLoading(false);
      }
    };

    fetchRequests();
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      <div className="flex flex-1">
        {/* Sidebar */}
        <aside className="bg-white shadow-lg h-screen w-64 fixed">
          <div className="p-6 h-full">
            <div className="flex items-center space-x-2 mb-6">
              <h1 className="text-3xl font-bold text-blue-800">iHUB</h1>
            </div>
            <nav>
              <ul className="space-y-2">
                <li>
                  <a
                    href="/"
                    className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200"
                  >
                    Tìm kiếm
                  </a>
                </li>
                <li>
                  <a
                    href="/email"
                    className="text-slate-600 bg-slate-300 text-blue-500 block p-2 rounded-lg transition duration-200"
                  >
                    Yêu cầu
                  </a>
                </li>
                <li>
                  <a
                    href="/reports"
                    className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200"
                  >
                    Báo cáo/Thống kê
                  </a>
                </li>
                <li>
                  <a
                    href="#"
                    className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200"
                  >
                    Danh mục
                  </a>
                </li>
                <li>
                  <a
                    href="/history"
                    className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200"
                  >
                    Lịch sử
                  </a>
                </li>
              </ul>
            </nav>
          </div>
        </aside>

        {/* Main Content */}
        <main className="flex-1 p-6 ml-64">
          <h2 className="text-xl font-semibold text-gray-800 mb-6 text-center">
            Danh sách yêu cầu qua email
          </h2>

          <div className="bg-white shadow-lg rounded-xl overflow-x-auto">
            {loading ? (
              <div className="p-6 text-center text-gray-500">
                Đang tải dữ liệu...
              </div>
            ) : error ? (
              <div className="p-6 text-center text-red-500">{error}</div>
            ) : (
              <table className="min-w-full divide-y divide-gray-200 table-fixed">
                <thead className="bg-gray-100">
                  <tr>
                    <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide w-12">
                      STT
                    </th>
                    <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide w-24">
                      Mã yêu cầu
                    </th>
                    <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide w-56">
                      Email
                    </th>
                    <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide w-64">
                      Tiêu đề
                    </th>
                    <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide w-96">
                      Nội dung
                    </th>
                    <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide w-48">
                      Ngày gửi
                    </th>
                    <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide w-32">
                      Trạng thái
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {requests.length > 0 ? (
                    requests.map((request, index) => (
                      <tr key={request.id}>
                        <td className="px-4 py-3 text-sm text-gray-900">
                          {index + 1}
                        </td>
                        <td className="px-4 py-3 text-sm text-gray-900">
                          {request.id}
                        </td>
                        <td
                          className="px-4 py-3 text-sm text-gray-900 truncate max-w-[220px]"
                          title={request.mail}
                        >
                          {request.mail}
                        </td>
                        <td
                          className="px-4 py-3 text-sm text-gray-900 truncate max-w-[250px]"
                          title={request.title}
                        >
                          {request.title}
                        </td>
                        <td
                          className="px-4 py-3 text-sm text-gray-900 truncate max-w-[350px]"
                          title={request.body}
                        >
                          {request.body}
                        </td>
                        <td className="px-4 py-3 text-sm text-gray-900">
                          {new Date(request.date).toLocaleString("vi-VN")}
                        </td>
                        <td className="px-4 py-3 text-sm text-gray-900">
                          <span
                            className={`px-2 py-1 rounded-full text-xs font-medium ${
                              request.status === "New"
                                ? "bg-green-100 text-green-800"
                                : "bg-gray-100 text-gray-800"
                            }`}
                          >
                            {request.status}
                          </span>
                        </td>
                      </tr>
                    ))
                  ) : (
                    <tr>
                      <td
                        colSpan={7}
                        className="px-6 py-4 text-center text-sm text-gray-500"
                      >
                        Không có yêu cầu nào
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            )}
          </div>
        </main>
      </div>
    </div>
  );
}
