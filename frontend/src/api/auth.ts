import http from "./request";
import type { ApiResponse } from "@/types/api";

export interface LoginRequest {
  username: string;
  password: string;
}

export interface RegisterRequest {
  username: string;
  password: string;
  email?: string;
  phone?: string;
}

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  expires_in: number;
}

export interface UserInfo {
  id: number;
  username: string;
  email: string | null;
  phone: string | null;
  avatar: string | null;
  role: string;
  status: number;
  created_at: string;
}

export const authApi = {
  login: (data: LoginRequest) =>
    http.post<ApiResponse<TokenResponse>>("/auth/login", data),

  register: (data: RegisterRequest) =>
    http.post<ApiResponse<UserInfo>>("/auth/register", data),

  refresh: (refreshToken: string) =>
    http.post<ApiResponse<TokenResponse>>("/auth/refresh", {
      refresh_token: refreshToken,
    }),

  getMe: () => http.get<ApiResponse<UserInfo>>("/users/me"),
};
