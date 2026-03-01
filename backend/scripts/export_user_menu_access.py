import argparse
import csv
import json
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

SCRIPT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MENU_JSON = str(SCRIPT_ROOT / 'exports' / 'menu_tree.json')
DEFAULT_OUTPUT = str(SCRIPT_ROOT / 'exports' / 'user_menu_access.csv')
DEFAULT_ENV_FILE = str(SCRIPT_ROOT / '.env.production')
FALLBACK_ENV_FILE = str(SCRIPT_ROOT / 'backend' / '.env.production')


def load_env_file(env_path: str) -> None:
    if not os.path.exists(env_path):
        return
    with open(env_path, 'r', encoding='utf-8') as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            key, value = line.split('=', 1)
            cleaned = value.strip()
            if (cleaned.startswith('"') and cleaned.endswith('"')) or (
                cleaned.startswith("'") and cleaned.endswith("'")
            ):
                cleaned = cleaned[1:-1]
            os.environ[key.strip()] = cleaned


def build_db_url(override_url: Optional[str] = None) -> str:
    if override_url:
        return override_url

    existing = os.getenv('DATABASE_URL')
    if existing:
        return existing.replace('postgresql+psycopg://', 'postgresql+psycopg://')

    host = os.getenv('DB_HOST', 'localhost')
    port = os.getenv('DB_PORT', '5432')
    user = os.getenv('DB_USER', 'postgres')
    password = os.getenv('DB_PASSWORD', '')
    db_name = os.getenv('DB_NAME', 'qmjy')

    url = URL.create(
        'postgresql+psycopg',
        username=user,
        password=password,
        host=host,
        port=int(port) if str(port).isdigit() else 5432,
        database=db_name,
    )
    return str(url)


def check_permission_match(user_permissions: List[str], required_permission: str) -> bool:
    if required_permission in user_permissions:
        return True
    if '*' in user_permissions:
        return True

    for user_perm in user_permissions:
        if user_perm.endswith('.*'):
            prefix = user_perm[:-2]
            if required_permission.startswith(prefix + '.'):
                return True

    if required_permission.endswith('.*'):
        prefix = required_permission[:-2]
        for user_perm in user_permissions:
            if user_perm.startswith(prefix + '.') or user_perm == prefix:
                return True

    parts = required_permission.split('.')
    for i in range(len(parts)):
        wildcard = '.'.join(parts[: i + 1]) + '.*'
        if wildcard in user_permissions:
            return True

    return False


def filter_menu_by_permissions(
    items: List[Dict[str, Any]],
    user_permissions: List[str],
    is_admin: bool = False,
) -> List[Dict[str, Any]]:
    if is_admin:
        return items

    filtered: List[Dict[str, Any]] = []
    for item in items:
        permissions = item.get('permissions')
        if permissions:
            has_required = any(
                check_permission_match(user_permissions, perm) for perm in permissions
            )
            if not has_required:
                continue

        children = item.get('children') or []
        if children:
            filtered_children = filter_menu_by_permissions(children, user_permissions, is_admin)
            if not filtered_children and not item.get('routeKey'):
                continue
            new_item = dict(item)
            new_item['children'] = filtered_children or []
            filtered.append(new_item)
        else:
            filtered.append(item)

    return filtered


def normalize_department(dept: Optional[str]) -> Optional[str]:
    if not dept:
        return None
    normalized = dept.strip()
    return normalized or None


def filter_menu_by_department(
    items: List[Dict[str, Any]],
    user_department: Optional[str],
    is_admin: bool = False,
    user_position: Optional[str] = None,
    parent_department: Optional[str] = None,
) -> List[Dict[str, Any]]:
    normalized_user_dept = normalize_department(user_department)

    is_top_level_position = user_position in {'董事长', '学术总监'}
    if is_top_level_position or is_admin:
        return items

    if not normalized_user_dept:
        return items

    filtered: List[Dict[str, Any]] = []

    for item in items:
        item_department = item.get('department') or parent_department

        required_positions = item.get('requiredPositions') or []
        if required_positions:
            if not user_position or user_position not in required_positions:
                continue

        def should_keep_item(dept: Optional[str]) -> bool:
            if not dept:
                return True
            if dept == 'common':
                return True
            if normalized_user_dept == '学术部' and dept in {'academic', 'common'}:
                return True
            if normalized_user_dept == '教质部' and dept in {'teaching_quality', 'common'}:
                return True
            return False

        children = item.get('children') or []
        if children:
            filtered_children = filter_menu_by_department(
                children,
                normalized_user_dept,
                is_admin,
                user_position,
                item_department,
            )
            if filtered_children:
                new_item = dict(item)
                new_item['children'] = filtered_children
                filtered.append(new_item)
                continue
            if not should_keep_item(item_department):
                continue
            new_item = dict(item)
            new_item['children'] = []
            filtered.append(new_item)
            continue

        if should_keep_item(item_department):
            filtered.append(item)

    return filtered


def filter_menu_by_permissions_and_department(
    items: List[Dict[str, Any]],
    user_permissions: List[str],
    user_department: Optional[str],
    is_admin: bool,
    user_position: Optional[str],
) -> List[Dict[str, Any]]:
    permission_filtered = filter_menu_by_permissions(items, user_permissions, is_admin)
    return filter_menu_by_department(
        permission_filtered,
        user_department,
        is_admin,
        user_position,
    )


def flatten_menu(items: List[Dict[str, Any]]) -> Iterable[Dict[str, Any]]:
    for item in items:
        children = item.get('children') or []
        if children:
            yield from flatten_menu(children)
        if item.get('path'):
            yield item


def load_menu_tree(menu_json_path: str) -> List[Dict[str, Any]]:
    with open(menu_json_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data.get('menus', [])


def main() -> None:
    parser = argparse.ArgumentParser(description='Export user menu access to CSV')
    parser.add_argument('--menu-json', default=DEFAULT_MENU_JSON)
    parser.add_argument('--output', default=DEFAULT_OUTPUT)
    parser.add_argument('--env-file', default=DEFAULT_ENV_FILE)
    parser.add_argument('--db-url', default=None)
    args = parser.parse_args()

    load_env_file(args.env_file)
    if args.env_file == DEFAULT_ENV_FILE and os.path.exists(FALLBACK_ENV_FILE):
        load_env_file(FALLBACK_ENV_FILE)
    db_url = build_db_url(args.db_url)

    menu_tree = load_menu_tree(args.menu_json)

    engine = create_engine(db_url)
    with engine.connect() as conn:
        users = conn.execute(text(
            """
            SELECT user_id, username, real_name, department, position, campus, role, is_superuser, status
            FROM public.users
            ORDER BY user_id
            """
        )).mappings().all()

        user_roles = conn.execute(text(
            """
            SELECT ur.user_id, r.role_id, r.code, r.name
            FROM public.user_roles ur
            JOIN public.roles r ON r.role_id = ur.role_id
            WHERE r.is_active = true
            """
        )).mappings().all()

        role_permissions = conn.execute(text(
            """
            SELECT rp.role_id, p.code
            FROM public.role_permissions rp
            JOIN public.permissions p ON p.permission_id = rp.permission_id
            WHERE p.is_active = true
            """
        )).mappings().all()

        export_approvers = set()
        try:
            approver_rows = conn.execute(text(
                """
                SELECT user_id
                FROM consult."咨询量导出审批人"
                WHERE is_active = true
                """
            )).mappings().all()
            export_approvers = {row['user_id'] for row in approver_rows}
        except Exception:
            export_approvers = set()

    role_ids_by_user: Dict[int, List[int]] = {}
    role_names_by_user: Dict[int, List[str]] = {}
    for row in user_roles:
        user_id = row['user_id']
        role_ids_by_user.setdefault(user_id, []).append(row['role_id'])
        role_names_by_user.setdefault(user_id, []).append(row['name'])

    permissions_by_role: Dict[int, List[str]] = {}
    for row in role_permissions:
        permissions_by_role.setdefault(row['role_id'], []).append(row['code'])

    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    with open(args.output, 'w', newline='', encoding='utf-8') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow([
            'real_name',
            'department',
            'position',
            'campus',
            'role_names',
            'menu_name',
            'menu_path',
        ])

        for user in users:
            user_id = user['user_id']
            role_names = role_names_by_user.get(user_id, [])
            permissions: List[str] = []

            if user.get('is_superuser'):
                permissions = ['*']
            else:
                role_ids = role_ids_by_user.get(user_id, [])
                permission_set = set()
                for role_id in role_ids:
                    permission_set.update(permissions_by_role.get(role_id, []))
                if user_id in export_approvers:
                    permission_set.add('consult.export.approve')
                permissions = sorted(permission_set)

            is_admin = user.get('role') == 'admin' or user.get('is_superuser')
            filtered_menu = filter_menu_by_permissions_and_department(
                menu_tree,
                permissions,
                user.get('department'),
                is_admin,
                user.get('position'),
            )

            accessible_items = list(flatten_menu(filtered_menu))
            if not accessible_items:
                writer.writerow([
                    user.get('real_name') or '',
                    user.get('department') or '',
                    user.get('position') or '',
                    user.get('campus') or '',
                    ';'.join(role_names),
                    '',
                    '',
                ])
                continue

            for item in accessible_items:
                writer.writerow([
                    user.get('real_name') or '',
                    user.get('department') or '',
                    user.get('position') or '',
                    user.get('campus') or '',
                    ';'.join(role_names),
                    item.get('label') or '',
                    item.get('path') or '',
                ])

    print(f"Export complete: {args.output}")


if __name__ == '__main__':
    main()
