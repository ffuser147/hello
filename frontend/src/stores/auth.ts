import { defineStore } from "pinia";
import { ref, computed } from "vue";
import { useRouter } from "vue-router";
import { authApi } from "@/api/auth";
import type { LoginRequest, UserInfo } from "@/api/auth";

export const useAuthStore = defineStore("auth", () => {
  const user = ref<UserInfo | null>(null);
  const accessToken = ref(localStorage.getItem("access_token") || "");
  const refreshToken = ref(localStorage.getItem("refresh_token") || "");
  const isAuthenticated = computed(() => !!accessToken.value);

  async function login(credentials: LoginRequest) {
    const res = await authApi.login(credentials);
    const tokenData = res.data.data;
    accessToken.value = tokenData.access_token;
    refreshToken.value = tokenData.refresh_token;
    localStorage.setItem("access_token", tokenData.access_token);
    localStorage.setItem("refresh_token", tokenData.refresh_token);
    await fetchUser();
  }

  async function register(data: {
    username: string;
    password: string;
    email?: string;
    phone?: string;
  }) {
    await authApi.register(data);
  }

  async function fetchUser() {
    try {
      const res = await authApi.getMe();
      user.value = res.data.data;
    } catch {
      logout();
    }
  }

  function logout() {
    accessToken.value = "";
    refreshToken.value = "";
    user.value = null;
    localStorage.clear();
    const router = useRouter();
    router.push("/login");
  }

  return {
    user,
    accessToken,
    refreshToken,
    isAuthenticated,
    login,
    register,
    fetchUser,
    logout,
  };
});
