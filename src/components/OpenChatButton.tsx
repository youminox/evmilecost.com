"use client";

export default function OpenChatButton({
  className = "btn btn-primary",
  children = "Ask AI EV Cost Advisor",
  prompt,
}: {
  className?: string;
  children?: React.ReactNode;
  prompt?: string;
}) {
  return (
    <button
      type="button"
      onClick={() => {
        window.dispatchEvent(
          new CustomEvent("emc:open-chat", { detail: { prompt } })
        );
      }}
      className={className}
    >
      {children}
    </button>
  );
}
