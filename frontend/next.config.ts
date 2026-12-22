import type { NextConfig } from "next";
import { apiUrl } from "./api/env.cjs";

const config: NextConfig = {
  devIndicators: false,
  env: { NEXT_PUBLIC_API_URL: apiUrl },
};

export default config;
