import http from "./request";
import type { ApiResponse } from "@/types/api";

export interface Room {
  id: number;
  name: string;
  icon: string | null;
  user_id: number;
  sort_order: number;
  created_at: string;
  updated_at: string;
}

export const roomApi = {
  list: () => http.get<ApiResponse<Room[]>>("/rooms"),
  get: (id: number) => http.get<ApiResponse<Room>>(`/rooms/${id}`),
  create: (data: { name: string; icon?: string; sort_order?: number }) =>
    http.post<ApiResponse<Room>>("/rooms", data),
  update: (id: number, data: { name?: string; icon?: string; sort_order?: number }) =>
    http.put<ApiResponse<Room>>(`/rooms/${id}`, data),
  remove: (id: number) => http.delete<ApiResponse<null>>(`/rooms/${id}`),
  getDevices: (id: number) => http.get<ApiResponse<unknown[]>>(`/rooms/${id}/devices`),
};
