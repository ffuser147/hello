import { createRouter, createWebHistory } from "vue-router";
import type { RouteRecordRaw } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const routes: RouteRecordRaw[] = [
  {
    path: "/login",
    name: "Login",
    component: () => import("@/views/Login.vue"),
    meta: { guest: true },
  },
  {
    path: "/register",
    name: "Register",
    component: () => import("@/views/Register.vue"),
    meta: { guest: true },
  },
  {
    path: "/",
    component: () => import("@/components/layout/AppLayout.vue"),
    meta: { requiresAuth: true },
    redirect: "/dashboard",
    children: [
      {
        path: "dashboard",
        name: "Dashboard",
        component: () => import("@/views/Dashboard.vue"),
      },
      {
        path: "rooms",
        name: "RoomList",
        component: () => import("@/views/RoomList.vue"),
      },
      {
        path: "rooms/:id",
        name: "RoomDetail",
        component: () => import("@/views/RoomDetail.vue"),
      },
      {
        path: "devices/:id",
        name: "DeviceControl",
        component: () => import("@/views/DeviceControl.vue"),
      },
      {
        path: "scenes",
        name: "SceneList",
        component: () => import("@/views/SceneList.vue"),
      },
      {
        path: "scenes/new",
        name: "SceneCreate",
        component: () => import("@/views/SceneEditor.vue"),
      },
      {
        path: "scenes/:id/edit",
        name: "SceneEdit",
        component: () => import("@/views/SceneEditor.vue"),
      },
      {
        path: "energy",
        name: "EnergyMonitor",
        component: () => import("@/views/EnergyMonitor.vue"),
      },
      {
        path: "alerts",
        name: "AlertCenter",
        component: () => import("@/views/AlertCenter.vue"),
      },
      {
        path: "profile",
        name: "UserProfile",
        component: () => import("@/views/UserProfile.vue"),
      },
      {
        path: "users",
        name: "UserManagement",
        component: () => import("@/views/UserManagement.vue"),
        meta: { requiresAuth: true, role: "admin" },
      },
    ],
  },
  {
    path: "/:pathMatch(.*)*",
    redirect: "/dashboard",
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, _from, next) => {
  const authStore = useAuthStore();

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    return next("/login");
  }
  if (to.meta.guest && authStore.isAuthenticated) {
    return next("/dashboard");
  }
  if (to.meta.role === "admin" && authStore.user?.role !== "admin") {
    return next("/dashboard");
  }
  next();
});

export default router;
