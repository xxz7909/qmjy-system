import { test, expect, Page, Route } from '@playwright/test'

const loginUser = {
  username: 'wangzexi',
  password: 'wangzexi123456',
  realName: '王泽熙',
}

const mockLoginPayload = {
  access_token: 'fake-access-token',
  refresh_token: 'fake-refresh-token',
  token_type: 'bearer',
  expires_in: 3600,
  user: {
    user_id: 1024,
    username: loginUser.username,
    real_name: loginUser.realName,
    email: 'wangzexi@qingmei.co',
    phone: '18800001111',
    department: '市场部',
    position: 'AI Agent',
    campus: '盛邦校区',
    role: 'STAFF',
    status: 'ACTIVE',
    is_superuser: false,
    created_at: '2024-01-01T00:00:00Z',
    updated_at: '2024-01-01T00:00:00Z',
  },
}

const mockCampuses = [
  {
    code: 'SB',
    name: '盛邦校区',
    short_name: '盛邦',
    city: '石家庄',
    address: '河北省石家庄市裕华区',
    contact_name: '李老师',
    contact_phone: '18800002222',
    is_active: true,
    created_at: '2024-01-01T00:00:00Z',
    updated_at: '2024-01-01T00:00:00Z',
  },
  {
    code: 'JM',
    name: '冀美校区',
    short_name: '冀美',
    city: '石家庄',
    address: '河北省石家庄市长安区',
    contact_name: '王老师',
    contact_phone: '18800003333',
    is_active: true,
    created_at: '2024-01-01T00:00:00Z',
    updated_at: '2024-01-01T00:00:00Z',
  },
]

async function mockLoginRequest(route: Route) {
  if (route.request().method() !== 'POST') {
    return route.continue()
  }

  const postData = route.request().postData() ?? ''
  const payload = new URLSearchParams(postData)

  expect(payload.get('username')).toBe(loginUser.username)
  expect(payload.get('password')).toBe(loginUser.password)

  await route.fulfill({
    status: 200,
    contentType: 'application/json',
    body: JSON.stringify(mockLoginPayload),
  })
}

async function mockCampusesRequest(route: Route) {
  await route.fulfill({
    status: 200,
    contentType: 'application/json',
    body: JSON.stringify(mockCampuses),
  })
}

async function prepareNetworkMocks(page: Page) {
  await page.route('**/api/v1/auth/login', mockLoginRequest)
  await page.route('**/api/v1/config/campuses', mockCampusesRequest)
}

test.describe('清美教育登录', () => {
  test('wangzexi 可以成功登录并进入校区信息仪表盘', async ({ page }) => {
    await prepareNetworkMocks(page)

    await page.goto('/login')
    await expect(page.getByRole('heading', { name: '清美教育' })).toBeVisible()

    await page.getByPlaceholder('用户名').fill(loginUser.username)
    await page.getByPlaceholder('密码').fill(loginUser.password)

    await Promise.all([
      page.waitForURL(/\/$/),
      page.getByRole('button', { name: /登.?录/ }).click()
    ])

    await expect(page).toHaveURL(/\/$/)

    const navbar = page.locator('header.ant-layout-header')
    await expect(navbar).toBeVisible()
    await expect(navbar).toContainText(loginUser.realName)

    await expect(page.getByRole('heading', { name: '校区信息' })).toBeVisible()
    await expect(page.getByRole('button', { name: '添加校区' })).toBeVisible()
  })
})
