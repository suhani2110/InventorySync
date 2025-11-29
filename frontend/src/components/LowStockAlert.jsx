import React from "react";

export default function LowStockAlert({ items }) {
  const low = items.filter((i) => i.quantity < i.min_stock);
  if (!low.length) return null;
  return (
    <div
      style={{
        background: "#fff3cd",
        padding: 10,
        marginBottom: 12,
        border: "1px solid #ffeeba",
      }}
    >
      <strong>Low stock alert:</strong>
      <ul>
        {low.map((i) => (
          <li key={i._id}>
            {i.name} (qty {i.quantity})
          </li>
        ))}
      </ul>
    </div>
  );
}
