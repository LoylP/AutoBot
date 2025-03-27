"use client";

import { useState } from "react";

const serviceOptions = {
  "Kênh truyền": [
    "SDwan+FTTH",
    "Cloud connect",
    "SD WAN_ILL",
    "Truyền số liệu - P2P",
    "Truyền số liệu - Carier Ethernet",
    "Truyền số liệu - MPLS",
    "Truyen dan - IPLC",
    "Truyen dan - IEPL",
    "Truyen dan - SDH",
    "Truyen dan - WDM",
    "Internet - NIX Only",
    "Internet - IP Transit",
    "Internet - GIA NIX",
    "Internet - GIA Only",
    "Internet - Peering",
    "Internet - 3G",
    "Internet - FTTH",
    "SDWAN70",
    "SDWAN40",
    "SDWAN120",
    "SDWAN200",
  ],
  "Tin nhắn": ["Zalo", "Brandname", "Mo-MT"],
  "Tổng đài": ["Voice OTP", "3CX", "Cloud CX", "Tổng đài Oncall"],
  "Trung tâm dữ liệu": ["Rack"],
  "Dịch vụ truyền hình": [],
};

export default function Home() {
  const [selectedGroup, setSelectedGroup] = useState<string>("");
  const [serviceList, setServiceList] = useState<string[]>([]);
  const [searchResults, setSearchResults] = useState<any[]>([]);

  const handleGroupChange = (event: React.ChangeEvent<HTMLSelectElement>) => {
    const group = event.target.value as keyof typeof serviceOptions;
    setSelectedGroup(group);
    setServiceList(group ? serviceOptions[group] || [] : []); // Nếu group rỗng thì set serviceList rỗng
  };

  const handleSearch = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    const form = e.currentTarget;
    const soHopDong = (form.elements.namedItem("soHopDong") as HTMLInputElement)
      .value;
    const maTrienKhai = (
      form.elements.namedItem("maTrienKhai") as HTMLInputElement
    ).value;
    const loaiDichVu = (
      form.elements.namedItem("loaiDichVu") as HTMLSelectElement
    ).value;
    const tenKhachHang = (
      form.elements.namedItem("tenKhachHang") as HTMLInputElement
    ).value;
    const diaChiTrienKhai = (
      form.elements.namedItem("diaChiTrienKhai") as HTMLInputElement
    ).value;

    const queryParams = new URLSearchParams({
      ...(soHopDong && { so_hop_dong: soHopDong }),
      ...(maTrienKhai && { ma_trien_khai: maTrienKhai }),
      ...(loaiDichVu &&
        loaiDichVu !== "Chọn loại dịch vụ..." && { loai_dv: loaiDichVu }), // Chỉ thêm nếu không phải giá trị mặc định
      ...(tenKhachHang && { ten_khach_hang: tenKhachHang }),
      ...(diaChiTrienKhai && { dia_chi_hd: diaChiTrienKhai }),
    }).toString();

    try {
      const response = await fetch(
        `http://10.102.196.135:8000/search?${queryParams}`,
        {
          method: "GET",
          headers: {
            "Content-Type": "application/json",
          },
        }
      );

      if (!response.ok) {
        throw new Error("Failed to fetch search results");
      }

      const data = await response.json();
      console.log("data: ", data);
      setSearchResults(data.results);
    } catch (error) {
      console.error("Error fetching search results:", error);
      setSearchResults([]);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      <div className="flex flex-1">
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
                    className="text-slate-600 hover:bg-slate-300 hover:text-blue-500 block p-2 rounded-lg transition duration-200"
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

        <main className="flex-1 p-6 ml-64">
          <h2 className="text-xl font-semibold text-gray-800 mb-6 text-center">
            Thông tin hợp đồng
          </h2>

          <form onSubmit={handleSearch}>
            <div className="bg-white shadow-lg rounded-xl p-6 mb-6">
              <h3 className="text-lg font-medium text-gray-700 mb-5">
                Thông tin yêu cầu
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Số hợp đồng
                  </label>
                  <input
                    type="text"
                    name="soHopDong"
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
                    name="maTrienKhai"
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
                    name="loaiDichVu"
                    className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                    disabled={!selectedGroup || serviceList.length === 0}
                  >
                    <option value="">Chọn loại dịch vụ...</option>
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
                    name="tenKhachHang"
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
                    name="diaChiTrienKhai"
                    className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                    placeholder="Nhập địa chỉ triển khai..."
                  />
                </div>
              </div>
              <button
                type="submit"
                className="mt-6 bg-blue-600 hover:bg-blue-700 text-white px-3 py-1 rounded-md shadow-md transition duration-200 mx-auto block text-sm"
              >
                Tìm kiếm
              </button>
            </div>
          </form>

          <div className="bg-white shadow-lg rounded-xl overflow-hidden">
            <div className="max-w-[1225px] overflow-x-auto">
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
                  {searchResults.length > 0 ? (
                    searchResults.map((result, index) => (
                      <tr key={index}>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {result.STT || index + 1}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {result["Số HĐ"] || result.so_hop_dong}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {result["Mã Triển Khai"] || result.ma_trien_khai}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {result["Tên KHG"] || result.ten_khach_hang}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {result["Loại dịch vụ"] || result.loai_dv}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {result["Địa chỉ triển khai"] || result.dia_chi_hd}
                        </td>
                      </tr>
                    ))
                  ) : (
                    <></>
                  )}
                </tbody>
              </table>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
