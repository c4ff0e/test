const paths = {
  plus: "M12 5v14M5 12h14",
  close: "M5 5l14 14M5 19 19 5",
  down: "m6 9 6 6 6-6",
  edit: "M4 16 16 4a2.83 2.83 0 0 1 4 4L8 20l-5 1 1-5ZM14 6l4 4",
  trash: "M3 6h18M9 6V3h6v3M6 6l1 15h10l1-15M10 10v7m4-7v7",
  moon: "M20.7 14A9 9 0 0 1 10 3.3 9 9 0 1 0 20.7 14Z",
  sun: "M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4",
};

export function Icon({ name }: { name: keyof typeof paths }) {
  return (
    <svg aria-hidden="true" className="size-5" viewBox="0 0 24 24" fill="none"
      stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round">
      <path d={paths[name]} />
    </svg>
  );
}
