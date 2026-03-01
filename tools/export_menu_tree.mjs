import fs from 'fs'
import path from 'path'
import ts from 'typescript'

const root = process.cwd()
const menuFile = path.join(root, 'frontend/config/ui/menuItems.tsx')
const routesFile = path.join(root, 'frontend/config/router/routes.ts')
const outputFile = path.join(root, 'exports/menu_tree.json')

const normalizeText = (text) => text.replace(/\s+/g, ' ').trim()

const parseSource = (filePath, scriptKind) => {
  const code = fs.readFileSync(filePath, 'utf8')
  return ts.createSourceFile(filePath, code, ts.ScriptTarget.Latest, true, scriptKind)
}

const getPropertyName = (name) => {
  if (!name) return null
  if (ts.isIdentifier(name)) return name.text
  if (ts.isStringLiteral(name) || ts.isNumericLiteral(name)) return name.text
  return name.getText()
}

const evaluateNode = (node, context) => {
  if (!node) return undefined

  if (ts.isStringLiteral(node) || ts.isNoSubstitutionTemplateLiteral(node)) {
    return node.text
  }

  if (ts.isNumericLiteral(node)) {
    return Number(node.text)
  }

  if (node.kind === ts.SyntaxKind.TrueKeyword) return true
  if (node.kind === ts.SyntaxKind.FalseKeyword) return false
  if (node.kind === ts.SyntaxKind.NullKeyword) return null

  if (ts.isParenthesizedExpression(node)) {
    return evaluateNode(node.expression, context)
  }

  if (ts.isAsExpression(node)) {
    return evaluateNode(node.expression, context)
  }

  if (ts.isPrefixUnaryExpression(node)) {
    const value = evaluateNode(node.operand, context)
    if (node.operator === ts.SyntaxKind.MinusToken && typeof value === 'number') {
      return -value
    }
    return value
  }

  if (ts.isArrayLiteralExpression(node)) {
    const result = []
    for (const element of node.elements) {
      if (ts.isSpreadElement(element)) {
        const spreadValue = evaluateNode(element.expression, context)
        if (Array.isArray(spreadValue)) {
          result.push(...spreadValue)
        }
        continue
      }
      result.push(evaluateNode(element, context))
    }
    return result
  }

  if (ts.isObjectLiteralExpression(node)) {
    const result = {}
    for (const prop of node.properties) {
      if (ts.isSpreadAssignment(prop)) {
        const spreadValue = evaluateNode(prop.expression, context)
        if (spreadValue && typeof spreadValue === 'object' && !Array.isArray(spreadValue)) {
          Object.assign(result, spreadValue)
        }
        continue
      }
      if (ts.isPropertyAssignment(prop)) {
        const key = getPropertyName(prop.name)
        if (!key) continue
        result[key] = evaluateNode(prop.initializer, context)
      } else if (ts.isShorthandPropertyAssignment(prop)) {
        const key = prop.name.text
        result[key] = context.get(key)
      }
    }
    return result
  }

  if (ts.isIdentifier(node)) {
    return context.get(node.text) ?? node.text
  }

  if (ts.isPropertyAccessExpression(node)) {
    return node.getText()
  }

  if (
    ts.isJsxElement(node) ||
    ts.isJsxSelfClosingElement(node) ||
    ts.isJsxFragment(node)
  ) {
    return normalizeText(node.getText())
  }

  if (ts.isTemplateExpression(node) || ts.isCallExpression(node) || ts.isConditionalExpression(node)) {
    return normalizeText(node.getText())
  }

  return normalizeText(node.getText())
}

const collectConstValues = (source) => {
  const context = new Map()
  for (const statement of source.statements) {
    if (!ts.isVariableStatement(statement)) continue
    for (const decl of statement.declarationList.declarations) {
      if (!ts.isIdentifier(decl.name) || !decl.initializer) continue
      const name = decl.name.text
      const value = evaluateNode(decl.initializer, context)
      context.set(name, value)
    }
  }
  return context
}

const menuSource = parseSource(menuFile, ts.ScriptKind.TSX)
const routeSource = parseSource(routesFile, ts.ScriptKind.TS)

const menuContext = collectConstValues(menuSource)
const routeContext = collectConstValues(routeSource)

const allMenus = menuContext.get('ALL_MENU_ITEMS') || []
const standaloneRoutes = routeContext.get('STANDALONE_ROUTES') || []
const coreDataRoutes = routeContext.get('CORE_DATA_ROUTES') || []

const allRoutes = [...standaloneRoutes, ...coreDataRoutes]
const routeByKey = new Map()
const routeByMenuKey = new Map()

for (const route of allRoutes) {
  if (route && route.key) {
    routeByKey.set(route.key, route)
  }
  if (route && route.menuKey) {
    routeByMenuKey.set(route.menuKey, route)
  }
}

const getFullPath = (route) => {
  if (!route) return ''
  if (route.type === 'core-data' && route.menuKey) {
    return `${route.path}?menu=${route.menuKey}`
  }
  return route.path || ''
}

const normalizeLabel = (label) => {
  if (label == null) return ''
  if (typeof label === 'string') return normalizeText(label)
  return normalizeText(String(label))
}

const attachPaths = (items) => {
  if (!Array.isArray(items)) return []
  return items.map((item) => {
    const result = {
      key: item.key || '',
      label: normalizeLabel(item.label),
      routeKey: item.routeKey || undefined,
      menuKey: item.menuKey || undefined,
      permissions: Array.isArray(item.permissions) ? item.permissions : undefined,
      requiredPositions: Array.isArray(item.requiredPositions) ? item.requiredPositions : undefined,
      department: item.department || undefined,
      type: item.type || undefined,
      path: '',
      children: [],
    }

    if (item.routeKey) {
      const route = routeByKey.get(item.routeKey)
      if (route) {
        result.path = getFullPath(route)
      }
    }

    if (!result.path && item.menuKey) {
      const route = routeByMenuKey.get(item.menuKey)
      if (route) {
        result.path = getFullPath(route)
      } else {
        result.path = `/academic/teaching-content?menu=${item.menuKey}`
      }
    }

    if (Array.isArray(item.children)) {
      result.children = attachPaths(item.children)
    } else {
      result.children = []
    }

    return result
  })
}

const menuTree = attachPaths(allMenus)

fs.mkdirSync(path.dirname(outputFile), { recursive: true })
fs.writeFileSync(
  outputFile,
  JSON.stringify({
    generatedAt: new Date().toISOString(),
    sourceFiles: {
      menuItems: path.relative(root, menuFile),
      routes: path.relative(root, routesFile),
    },
    menus: menuTree,
  }, null, 2),
  'utf8'
)

console.log(`Menu tree written to ${path.relative(root, outputFile)}`)
