#!/usr/bin/env python3
"""
Import users from a tab-separated roster into public.users.
Expected columns (strict): campus, position, real_name
Optional leading user_id is supported. Legacy 5-column rows are still accepted.
Default password: <real_name pinyin> + 123456
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime
from typing import List, Dict, Optional, Tuple

# Add project path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
sys.path.append(PROJECT_ROOT)

from app.core.database import SessionLocal
from app.models.user import User, UserRole, UserStatus
from app.core.security import security_manager

try:
    from pypinyin import lazy_pinyin  # type: ignore
except Exception as exc:  # pragma: no cover
    print("ERROR: pypinyin not installed. Run: python -m pip install pypinyin", file=sys.stderr)
    raise SystemExit(1) from exc


ROSTER_TEXT = r"""
0	管理中心	系统管理员	系统管理员	系统管理员
1	管理中心	运营部	董事长	王晔
2	管理中心	运营部	运营总监	冯钰
3	河北冀美校区	咨询部	校区校长	韩俊萍
4	管理中心	运营部	运营部专员	张俊峰
5	管理中心	市场部	市场部经理	韩维明
6	管理中心	市场部	市场部副经理	康青
7	管理中心	市场部	市场部助理	薛跃华
8	管理中心	市场部	网络咨询主管	吕玉策
9	管理中心	市场部	SEM竞价	张立臣
10	管理中心	市场部	SEM竞价	殷立园
11	管理中心	市场部	SEM竞价	杜兵
12	管理中心	市场部	SEM竞价	郝东风
13	管理中心	市场部	网络咨询师	商冰雨
14	管理中心	市场部	网络咨询师	张肖肖
15	管理中心	市场部	网络咨询师	梁玉超
16	管理中心	市场部	网络咨询师	朱婷婷
17	管理中心	市场部	网络咨询师	李博洋
18	管理中心	市场部	平面设计师	王伟
19	管理中心	市场部	新媒体剪辑	陈雷
20	管理中心	市场部	AI研发专员	张宇行
21	管理中心	市场部	AI研发专员	王泽熙
22	管理中心	教质部	教质总监	孙宏岩
23	管理中心	学术部	学术总监	杜鹏涛
24	管理中心	财务部	财务总监	窦建茹
25	管理中心	财务部	财务部专员	鲍玲娟
26	管理中心	人资行政部	人资总监	管璇
27	管理中心	人资行政部	人资主管	刘洁琼
28	管理中心	人资行政部	人事部专员	石军芳
30	河北盛邦校区	渠道部	渠道副校长	李会霞
31	河北盛邦校区	渠道部	渠道人资	吉云格
32	河北盛邦校区	渠道部	渠道人资	靳俊民
33	河北盛邦校区	渠道部	渠道部新媒体	王一帆
34	河北石美校区	渠道部	渠道人资	高江涛
35	河北冀美校区	渠道部	渠道经理	蔡琛
36	河北冀美校区	渠道部	渠道人资	曾庆玲
37	河北冀美校区	渠道部	渠道人资	刘东洋
38	广西桂美校区	渠道部	渠道经理	黄守胜
39	河北盛邦校区	咨询部	前端副校长	李金雷
40	河北盛邦校区	咨询部	分析规划师主管	张林华
41	河北盛邦校区	咨询部	分析规划师助理	高月
42	河北盛邦校区	咨询部	分析规划师专员	计冬玲
43	河北盛邦校区	咨询部	分析规划师专员	董素娜
44	河北盛邦校区	咨询部	分析规划师专员	刘萌
45	河北盛邦校区	咨询部	分析规划师专员	李惠芬
48	河北冀美校区	咨询部	校区副(代理)校长	尚笑莹
49	河北冀美校区	咨询部	分析规划师主管	聂丽
50	河北冀美校区	咨询部	分析规划师主管	陈晨
51	河北冀美校区	咨询部	分析规划师助理	赵红娟
52	河北冀美校区	咨询部	分析规划师专员	韩霞
53	河北冀美校区	咨询部	分析规划师专员	韩晓充
54	河北冀美校区	咨询部	分析规划师专员	焦义肖
55	河北冀美校区	咨询部	分析规划师专员	刘培培
56	山西太美校区	咨询部	分析规划师主管	王红杰
57	山西晋美校区	咨询部	分析规划师专员	王慧
58	山西晋美校区	咨询部	分析规划师专员	李楠
59	山西晋美校区	咨询部	分析规划师专员	马江华
60	山西晋美校区	咨询部	分析规划师专员	邬自敏
61	山西晋美校区	咨询部	分析规划师专员	李莹
63	山西晋美校区	咨询部	分析规划师助理	卫泽璇
64	山西原美校区	咨询部	校区副(代理)校长	吴倩
65	山西原美校区	渠道部	校区副(代理)校长	李仙花
66	山西原美校区	咨询部	分析规划师主管	汤佳佳
68	山西原美校区	咨询部	分析规划师专员	郭媛
69	山西原美校区	咨询部	分析规划师专员	崔越
71	山西原美校区	咨询部	分析规划师助理	闫娇
74	广西桂美校区	咨询部	分析规划师专员	肖冉
75	广西桂美校区	咨询部	分析规划师专员	谢佩璇
76	广西桂美校区	咨询部	分析规划师专员	陆杨丽
78	广西桂美校区	咨询部	分析规划师专员	黄彩云
79	广西桂美校区	咨询部	分析规划师专员	韦桂密
80	河北盛邦校区	教质部	后端副校长	马晴
81	河北盛邦校区	教质部	教质经理	郭彩兰
82	河北盛邦校区	教质部	教质副经理	姜楠
83	河北盛邦校区	教质部	班主任	周晓森
84	河北盛邦校区	教质部	班主任	张钰雯
85	河北盛邦校区	教质部	班主任	马超武
86	河北盛邦校区	教质部	班主任	李晓平
91	河北冀美校区	教质部	班主任	侯定泽
92	河北冀美校区	教质部	教质副经理	马贵青
93	河北冀美校区	教质部	班主任	李海艳
94	河北冀美校区	教质部	班主任	王亚楠
95	河北冀美校区	教质部	教质经理	王宁飞
96	河北冀美校区	教质部	班主任	李世杰
97	河北石美校区	教质部	后端校长	韩亚萍
99	河北石美校区	教质部	后端副校长	赵静
100	河北石美校区	教质部	班主任	张辰颖
101	河北石美校区	教质部	班主任	李茜
102	河北石美校区	教质部	教质副经理	刘会会
103	河北石美校区	教质部	班主任	李一诺
104	河北石美校区	教质部	班主任	张彦萌
105	山西晋美校区	教质部	班主任	刘芬红
107	山西晋美校区	教质部	班主任	陈志华
108	山西晋美校区	教质部	教质副经理	聂雪松
109	山西晋美校区	教质部	教质经理	胡密
110	山西晋美校区	教质部	班主任	王楠
111	山西晋美校区	教质部	班主任	张星
112	山西原美校区	教质部	教质经理	武泽芳
113	山西原美校区	教质部	班主任	袁静
114	山西原美校区	教质部	教质副经理	娄志奇
115	山西太美校区	教质部	班主任	王雪
116	山西太美校区	教质部	教质经理	冯晓佩
117	广西桂美校区	教质部	后端副校长	刘积家
118	广西桂美校区	教质部	班主任	张远平
119	广西桂美校区	教质部	班主任	覃健美
120	河北盛邦校区	学术部	学术经理	闫梦雷
121	河北盛邦校区	学术部	学术部教员	李建峰
122	河北盛邦校区	学术部	学术部教员	张建新
123	河北盛邦校区	学术部	学术部教员	田耀华
124	河北盛邦校区	学术部	学术部教员	贾翠萍
125	河北盛邦校区	学术部	学术部教员	胡志伟
126	河北盛邦校区	学术部	学术部教员	王任厅
127	河北盛邦校区	学术部	学术部教员	刘泽龙
128	河北盛邦校区	学术部	学术部教员	赵鹏程
129	河北盛邦校区	学术部	学术部教员	梁爽
130	河北盛邦校区	学术部	学术部教员	王学军
132	河北冀美校区	学术部	后端副校长	赵亮
133	河北冀美校区	学术部	学术副经理	侯运通
134	河北冀美校区	学术部	学术部教员	李世峰
135	河北冀美校区	学术部	学术部教员	路明月
136	河北冀美校区	学术部	学术副经理	沈玉坤
137	河北冀美校区	学术部	学术部教员	徐洋
138	河北冀美校区	学术部	学术部教员	吕晓静
139	河北冀美校区	学术部	学术部教员	王鹏博
140	河北冀美校区	学术部	学术部教员	冯自豪
141	河北冀美校区	学术部	学术部教员	苏珍
143	河北冀美校区	学术部	学术部教员	甘雨
144	河北石美校区	学术部	学术经理	张志恒
145	河北石美校区	学术部	学术副经理	姜东亮
146	河北石美校区	学术部	学术部教员	温强
147	河北石美校区	学术部	学术部教员	任淑玲
148	河北石美校区	学术部	学术部教员	马世超
149	河北石美校区	学术部	学术部教员	钱肖蒙
150	河北石美校区	学术部	学术部教员	贾世通
151	河北石美校区	学术部	学术部教员	党彦春
152	河北石美校区	学术部	学术部教员	孟伟良
153	河北石美校区	学术部	学术部教员	刘婷
154	河北石美校区	学术部	学术部教员	李杰龙
155	河北石美校区	学术部	学术部教员	翟亮亮
158	河北石美校区	学术部	学术部教员	梁政
159	山西晋美校区	学术部	学术部教员	牛俊飞
161	山西晋美校区	学术部	学术部教员	成开元
162	山西晋美校区	学术部	学术部教员	郭蓉
163	山西晋美校区	学术部	学术部教员	程丽君
164	山西晋美校区	学术部	后端副校长	刘华康
165	山西晋美校区	学术部	学术副经理	冯月
166	山西晋美校区	学术部	学术部教员	贾瑞敏
167	山西晋美校区	学术部	学术部教员	崔帆
168	山西原美校区	渠道部	后端副校长	崔含宇
169	山西原美校区	学术部	学术部教员	池凌波
170	山西原美校区	学术部	学术部教员	史文杰
171	山西原美校区	学术部	学术部教员	王澍
172	山西原美校区	学术部	学术部教员	岳锋
173	山西原美校区	学术部	学术部经理	韩艳威
175	山西原美校区	学术部	学术部教员	孙也
176	山西太美校区	学术部	后端副校长	王阳
177	山西太美校区	学术部	学术部教员	乔壮伟
178	山西太美校区	学术部	学术部教员	孟嘉懿
179	广西桂美校区	学术部	学术副经理	何汕
180	广西桂美校区	学术部	学术部教员	李桂河
182	广西桂美校区	学术部	学术部教员	李幼冰
183	广西桂美校区	学术部	学术部经理	伍瑶
184	广西桂美校区	学术部	学术部副经理	李肖猜
185	广西桂美校区	学术部	学术部教员	李福耀
186	河北盛邦校区	财务部	财务部专员	赵丽红
187	河北冀美校区	财务部	财务部专员	杜欢
188	山西晋美校区	财务部	财务部专员	陈晓丽
189	山西原美校区	财务部	财务部专员	郁艳玲
190	广西桂美校区	财务部	财务部专员	顾元群
198	河北盛邦校区	学术部	学术部教员	孙良
199	河北盛邦校区	学术部	学术部教员	魏子健
201	河北盛邦校区	咨询部	分析规划师专员	杨阳
202	河北盛邦校区	咨询部	分析规划师专员	王胜杰
203	河北盛邦校区	咨询部	分析规划师专员	倪铁源
204	河北冀美校区	教质部	班主任	易芷汀
205	河北冀美校区	咨询部	分析规划师专员	徐立娜
206	河北冀美校区	咨询部	分析规划师专员	康盼霞
207	河北冀美校区	咨询部	分析规划师专员	卢亚婷
208	山西晋美校区	咨询部	分析规划师助理	段琴琴
209	山西晋美校区	咨询部	分析规划师助理	田鹏宇
210	山西原美校区	学术部	学术部教员	杜耀东
211	山西原美校区	咨询部	分析规划师助理	王易珂
212	山西太美校区	渠道部	渠道部校长	张鹏
213	山西太美校区	学术部	学术部教员	回华伟
214	广西桂美校区	咨询部	前端校长	陈旭
215	广西桂美校区	咨询部	前端校长	李海洋
216	广西桂美校区	咨询部	分析规划师专员	莫海
217	广西桂美校区	咨询部	分析规划师助理	梁月雅
"""


def determine_user_role(position: str, department: str, real_name: str) -> UserRole:
    if any(key in position for key in ["系统管理员", "管理员"]) or real_name == "系统管理员":
        return UserRole.ADMIN
    if any(key in position for key in ["校长", "总监", "经理", "主管", "董事长"]):
        return UserRole.MANAGER
    if any(key in position for key in ["讲师", "老师", "班主任", "教质"]):
        return UserRole.TEACHER
    if any(key in position for key in ["咨询师", "咨询", "网聊", "客服", "分析规划师"]):
        return UserRole.CONSULTANT
    if "人资" in department or "行政" in department:
        return UserRole.STAFF
    return UserRole.STAFF


def parse_roster(text: str) -> List[Dict[str, str]]:
    rows: List[Dict[str, str]] = []
    for raw_line in text.strip().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = [p for p in line.split("\t") if p]
        if len(parts) < 3:
            parts = [p for p in line.split() if p]
        if len(parts) < 3:
            raise ValueError(f"Invalid row: {line}")

        user_id: Optional[str] = None
        department = ""

        if len(parts) >= 5:
            if parts[0].isdigit():
                user_id = parts[0]
            campus = parts[1]
            department = parts[2]
            position = parts[3]
            real_name = parts[4]
        elif len(parts) == 4:
            if not parts[0].isdigit():
                raise ValueError(
                    f"Invalid row (expected id + campus + position + name): {line}"
                )
            user_id = parts[0]
            campus = parts[1]
            position = parts[2]
            real_name = parts[3]
        else:
            campus, position, real_name = parts

        rows.append(
            {
                "user_id": user_id or "",
                "campus": campus,
                "department": department,
                "position": position,
                "real_name": real_name,
            }
        )
    return rows


def to_pinyin(name: str) -> str:
    return "".join(lazy_pinyin(name)).lower()


def ensure_unique_username(base: str, existing: set[str], user_id: Optional[str]) -> str:
    if not base:
        base = f"user{user_id or ''}".strip()
    if base not in existing:
        return base
    if user_id:
        candidate = f"{base}{user_id}"
        if candidate not in existing:
            return candidate
    suffix = 2
    while True:
        candidate = f"{base}{suffix}"
        if candidate not in existing:
            return candidate
        suffix += 1


def import_users(dry_run: bool = False, use_id: bool = False) -> None:
    db = SessionLocal()
    try:
        rows = parse_roster(ROSTER_TEXT)
        existing_usernames = {u.username for u in db.query(User.username).all() if u.username}
        existing_real_names = {u.real_name for u in db.query(User.real_name).all() if u.real_name}

        created = 0
        skipped = 0

        for row in rows:
            real_name = row["real_name"].strip()
            campus = row["campus"].strip()
            department = row["department"].strip()
            position = row["position"].strip()
            user_id = row.get("user_id")

            # Skip if real_name already exists (avoid duplicates)
            if real_name in existing_real_names:
                skipped += 1
                continue

            base = to_pinyin(real_name)
            username = ensure_unique_username(base, existing_usernames, user_id)
            password_plain = f"{base}123456" if base else "user123456"

            role = determine_user_role(position, department, real_name)
            is_superuser = role == UserRole.ADMIN

            user = User(
                username=username,
                password_hash=security_manager.get_password_hash(password_plain),
                real_name=real_name,
                department=department,
                position=position,
                campus=campus,
                role=role,
                status=UserStatus.ACTIVE,
                is_superuser=is_superuser,
            )

            if use_id and user_id is not None:
                try:
                    user.user_id = int(user_id)
                except ValueError:
                    pass

            db.add(user)
            existing_usernames.add(username)
            existing_real_names.add(real_name)
            created += 1

        if dry_run:
            db.rollback()
        else:
            db.commit()

        print("Import complete")
        print(f"  Created: {created}")
        print(f"  Skipped: {skipped}")
        print("  Default password rule: <real_name pinyin> + 123456")
    except Exception as exc:
        db.rollback()
        raise
    finally:
        db.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Import users from roster text")
    parser.add_argument("--dry-run", action="store_true", help="Preview without committing")
    parser.add_argument("--use-id", action="store_true", help="Use provided ID as user_id")
    args = parser.parse_args()

    import_users(dry_run=args.dry_run, use_id=args.use_id)


if __name__ == "__main__":
    main()
