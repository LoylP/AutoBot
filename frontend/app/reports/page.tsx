"use client";

import { useState, useEffect } from "react";

export default function Reports() {
  const [classifiedData, setClassifiedData] = useState<any[]>([]);
  const [evaluationReport, setEvaluationReport] = useState<any[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchReports = async () => {
      try {
        const response = await fetch("http://10.102.196.135:8000/get_reports", {
          method: "GET",
          headers: {
            "Content-Type": "application/json",
          },
        });

        if (!response.ok) {
          throw new Error("Failed to fetch report");
        }

        const data = await response.json();
        setClassifiedData(data.classified_data || []);
        setEvaluationReport(data.evaluation_report || []);
        setLoading(false);
      } catch (err) {
        console.error("Error fetching reports:", err);
        setError("Không thể tải báo cáo");
        setLoading(false);
      }
    };

    fetchReports();
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      <div className="flex flex-1">
        {/* Sidebar */}
        <aside className="bg-white shadow-lg h-screen w-64 fixed">
          <div className="p-6 h-full">
            <h1 className="text-3xl font-bold text-blue-800 mb-6">iHUB</h1>
            <nav>
              <ul className="space-y-2">
                <li>
                  <a
                    href="/"
                    className="block p-2 rounded-lg hover:bg-slate-300 hover:text-blue-500"
                  >
                    Tìm kiếm
                  </a>
                </li>
                <li>
                  <a
                    href="/email"
                    className="block p-2 rounded-lg hover:bg-slate-300 hover:text-blue-500"
                  >
                    Yêu cầu
                  </a>
                </li>
                <li>
                  <a
                    href="/reports"
                    className="block p-2 rounded-lg bg-slate-300 text-blue-500"
                  >
                    Báo cáo/Thống kê
                  </a>
                </li>
                <li>
                  <a
                    href="#"
                    className="block p-2 rounded-lg hover:bg-slate-300 hover:text-blue-500"
                  >
                    Danh mục
                  </a>
                </li>
                <li>
                  <a
                    href="/history"
                    className="block p-2 rounded-lg hover:bg-slate-300 hover:text-blue-500"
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
            Báo cáo Case
          </h2>

          {loading ? (
            <div className="text-center text-gray-500">Đang tải dữ liệu...</div>
          ) : error ? (
            <div className="text-center text-red-500">{error}</div>
          ) : (
            <>
              {/* BẢNG 1: PHÂN LOẠI */}
              <h3 className="text-lg font-semibold text-gray-700 mb-2">
                📋 Kết quả phân loại yêu cầu
              </h3>
              <div
                className={`bg-white shadow-lg rounded-xl overflow-auto mb-8 ${
                  classifiedData.length > 20
                    ? "max-h-[700px] overflow-y-auto"
                    : ""
                }`}
              >
                <table className="min-w-full divide-y divide-gray-200">
                  <thead className="bg-gray-100">
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        STT
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Mã yêu cầu
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Nội dung
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Email
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Search_DC
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Search_SHD_DC
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Phân công BOT
                      </th>
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {classifiedData.map((item, index) => (
                      <tr key={`${item.mail_id}-${index}`}>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {index + 1}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item.mail_id}
                        </td>
                        <td
                          className="px-4 py-2 text-sm text-gray-900 max-w-xs truncate"
                          title={item.cmt}
                        >
                          {item.cmt.length > 100
                            ? `${item.cmt.slice(0, 100)}...`
                            : item.cmt}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item.Email ?? "-"}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item.Search_DC ?? "-"}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item.Search_SHD_DC ?? "-"}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item["Phân công BOT"] ?? "-"}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {/* BẢNG 2: ĐÁNH GIÁ */}
              <h3 className="text-lg font-semibold text-gray-700 mb-2">
                📊 Báo cáo đánh giá hiệu quả xử lý bot
              </h3>
              <div className="bg-white shadow-lg rounded-xl overflow-auto">
                <table className="min-w-full divide-y divide-gray-200">
                  <thead className="bg-gray-100">
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Danh mục
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Số lượng
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Tỷ lệ bot xử lý
                      </th>
                      <th className="px-4 py-3 text-left text-sm font-semibold text-gray-600">
                        Giá trị có trọng số
                      </th>
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {evaluationReport.map((item, index) => (
                      <tr key={`${item["Danh mục"]}-${index}`}>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item["Danh mục"]}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item["Số lượng"]}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item["Tỷ lệ bot xử lý"]}
                        </td>
                        <td className="px-4 py-2 text-sm text-gray-900">
                          {item["Giá trị có trọng số"]}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </>
          )}
        </main>
      </div>
    </div>
  );
}
