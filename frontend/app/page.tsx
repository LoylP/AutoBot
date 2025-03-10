"use client"

import { useState } from "react";

const serviceOptions = {
  "Kênh truyền": [
    "SDwan+FTTH", "Cloud connect", "SD WAN_ILL", "Truyền số liệu - P2P", 
    "Truyền số liệu - Carier Ethernet", "Truyền số liệu - MPLS", "Truyen dan - IPLC", 
    "Truyen dan - IEPL", "Truyen dan - SDH", "Truyen dan - WDM", "Internet - NIX Only", 
    "Internet - IP Transit", "Internet - GIA NIX", "Internet - GIA Only", "Internet - Peering", 
    "Internet - 3G", "Internet - FTTH", "SDWAN70", "SDWAN40", "SDWAN120", "SDWAN200"
  ],
  "Tin nhắn": ["Zalo", "Brandname", "Mo-MT"],
  "Tổng đài": ["Voice OTP", "3CX", "Cloud CX", "Tổng đài Oncall"],
  "Trung tâm dữ liệu": ["Rack"],
  "Dịch vụ truyền hình": [],
};

export default function Home() {

  const [selectedGroup, setSelectedGroup] = useState<string>("");
  const [serviceList, setServiceList] = useState<string[]>([]);

  const handleGroupChange = (event: React.ChangeEvent<HTMLSelectElement>) => {
    const group = event.target.value as keyof typeof serviceOptions;
    setSelectedGroup(group);

    setServiceList(serviceOptions[group] || []);
  };
  
  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      {/* Main Content with Sidebar */}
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
                  <a href="/" className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200">
                    Tìm kiếm
                  </a>
                </li>
                <li>
                  <a href="/email" className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200">
                    Yêu cầu
                  </a>
                </li>
                <li>
                  <a href="#" className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200">
                    Báo cáo/Thống kê
                  </a>
                </li>
                <li>
                  <a href="#" className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200">
                    Danh mục
                  </a>
                </li>
                <li>
                  <a href="#" className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200">
                    Lịch sử
                  </a>
                </li>
              </ul>
            </nav>
          </div>
        </aside>

        {/* Main Content Area */}
        <main className="flex-1 p-6 ml-64">
          {/* Title */}
          <h2 className="text-xl font-semibold text-gray-800 mb-6 text-center">
            Thông tin hợp đồng
          </h2>

          {/* Form */}
          <div className="bg-white shadow-lg rounded-xl p-6 mb-6">
            <h3 className="text-lg font-medium text-gray-700 mb-5">Thông tin yêu cầu</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Số hợp đồng
                </label>
                <input
                  type="text"
                  className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  placeholder="Nhập số hợp đồng..."
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Mã triển khai
                </label>
                <input
                  type="text"
                  className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  placeholder="Nhập mã triển khai..."
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Nhóm dịch vụ
                </label>
                <select
                  className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  value={selectedGroup}
                  onChange={handleGroupChange}
                >
                  <option value="">Chọn nhóm dịch vụ...</option>
                  {Object.keys(serviceOptions).map((group) => (
                    <option key={group} value={group}>
                      {group}
                    </option>
                  ))}
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Loại dịch vụ
                </label>
                <select
                  className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  disabled={!selectedGroup || serviceList.length === 0}
                >
                  <option>Chọn loại dịch vụ...</option>
                  {serviceList.map((service) => (
                    <option key={service} value={service}>
                      {service}
                    </option>
                  ))}
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Tên khách hàng
                </label>
                <input
                  type="text"
                  className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  placeholder="Nhập tên khách hàng..."
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Địa chỉ triển khai
                </label>
                <input
                  type="text"
                  className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  placeholder="Nhập địa chỉ triển khai..."
                />
              </div>
            </div>
            <button className="mt-6 bg-blue-600 hover:bg-blue-700 text-white px-3 py-1 rounded-md shadow-md transition duration-200 mx-auto block text-sm">
              Tìm kiếm
            </button>
          </div>

          {/* Table */}
          <div className="bg-white shadow-lg rounded-xl overflow-hidden">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-100">
                <tr>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide">
                    STT
                  </th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide">
                    Số hợp đồng
                  </th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide">
                    Mã triển khai
                  </th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide">
                    Tên khách hàng
                  </th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide">
                    Loại dịch vụ
                  </th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-600 uppercase tracking-wide">
                    Địa chỉ HD
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                <tr>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    1
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    HNLC01141
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    AGLDS2455
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    CÔNG TY TNHH MEDATEC VIỆT NAM
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    Kênh truyền
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    Số 42 - 44 Phố Nghĩa Dũng, Phường Phúc Xá, Quận Ba Đình, TP. Hà Nội,
                    Việt Nam
                  </td>
                </tr>
                <tr>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    2
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    HNIDA1665
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    AGLL0000
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    NGÂN HÀNG THƯƠNG MẠI CỔ PHẦN VIỆT NAM THNH VỊNG
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    Kênh truyền
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    Số 89 Láng Hà, Phường Láng Hà, Quận Đống Đa, Hà Nội, Việt Nam
                  </td>
                </tr>
                {/* Thêm các hàng khác tương tự nếu cần */}
              </tbody>
            </table>
          </div>
        </main>
      </div>
    </div>
  );
}