import React, { useEffect, useState } from "react";
import api, { setAuthToken } from "../api/apiClient";
import LowStockAlert from "../components/LowStockAlert";

export default function Dashboard() {
  const [items, setItems] = useState([]);
  useEffect(() => {
    const token = localStorage.getItem("token");
    setAuthToken(token);
    fetchItems();
  }, []);

  async function fetchItems() {
    const res = await api.get("/items");
    setItems(res.data);
  }

  return (
    <div style={{ padding: 20 }}>
      <h1>Inventory Dashboard</h1>
      <LowStockAlert items={items} />
      <table border="1" cellPadding="6">
        <thead>
          <tr>
            <th>Name</th>
            <th>SKU</th>
            <th>Qty</th>
            <th>Min Stock</th>
          </tr>
        </thead>
        <tbody>
          {items.map((it) => (
            <tr key={it._id}>
              <td>{it.name}</td>
              <td>{it.sku}</td>
              <td>{it.quantity}</td>
              <td>{it.min_stock}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
