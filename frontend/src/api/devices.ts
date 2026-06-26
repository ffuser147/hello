import http from "./request";
import type { ApiResponse } from "@/types/api";

export interface Device {
  id: number;
  name: string;
  type: string;
  room_id: number | null;
  icon: string | null;
  status: string;
  power: string;
  attributes: Record<string, unknown> | null;
  created_at: string;
  updated_at: string;
}

export interface DeviceStatusEvent {
  device_id: number;
  type: string;
  status: string;
  power: string;
  attributes: Record<string, unknown>;
  updated_at: string;
}

export const deviceApi = {
  list: (params?: { room_id?: number; type?: string }) =>
    http.get<ApiResponse<Device[]>>("/devices", { params }),
  get: (id: number) =>
    http.get<ApiResponse<Device>>(`/devices/${id}`),
  create: (data: Partial<Device>) =>
    http.post<ApiResponse<Device>>("/devices", data),
  update: (id: number, data: Partial<Device>) =>
    http.put<ApiResponse<Device>>(`/devices/${id}`, data),
  remove: (id: number) =>
    http.delete<ApiResponse<null>>(`/devices/${id}`),
  control: (id: number, action: string, params: Record<string, unknown>) =>
    http.post<ApiResponse<Device>>(`/devices/${id}/control`, { action, params }),
};
