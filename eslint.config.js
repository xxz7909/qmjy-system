// eslint.config.js

import js from "@eslint/js";
import globals from "globals";
import tseslint from "typescript-eslint";
import react from "eslint-plugin-react";
import reactHooks from "eslint-plugin-react-hooks";
import prettier from "eslint-plugin-prettier";

// 用 typescript-eslint 提供的 helper 来生成 flat config
export default tseslint.config(
  // 忽略文件（等价于旧时代的 .eslintignore）
  {
    ignores: [
      "node_modules",
      "dist",
      "build",
      "coverage",
      "*.log",
      "*.lock",
      "vite.config.*",
      "*.snap",
      "frontend/old-src",
      "temp",
      ".tmp",
      "backend/**/__pycache__",
    ],
  },

  // JS 推荐规则
  js.configs.recommended,

  // TS 推荐规则（这里用的就是 typescript-eslint 提供的 flat config）
  ...tseslint.configs.recommended,

  // 项目自己的前端配置
  {
    files: ["frontend/**/*.{js,jsx,ts,tsx}"],

    languageOptions: {
      ecmaVersion: 2022,
      sourceType: "module",
      globals: {
        ...globals.browser,
        ...globals.node,
      },
    },

    plugins: {
      react,
      "react-hooks": reactHooks,
      prettier,
    },

    settings: {
      react: {
        version: "detect",
      },
    },

    rules: {
      semi: "off",
      // 让 prettier 的结果以 warning 形式提示
      "prettier/prettier": "warn",

      // React 17+ 不需要每个文件都 import React
      "react/react-in-jsx-scope": "off",
    },
  }
);
