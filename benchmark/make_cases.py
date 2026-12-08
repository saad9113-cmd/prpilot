import json, os, glob

CASES = {
 "sql_1": ([1], 'const q = "SELECT * FROM users WHERE id = " + req.params.id;'),
 "sql_2": ([1], 'cursor.execute("SELECT * FROM users WHERE name = \'" + name + "\'")'),
 "sql_3": ([1], 'db.query(`DELETE FROM carts WHERE user = ${req.body.user}`);'),
 "secret_1": ([1], 'const dbPassword = "hunter2-fake-password";'),
 "secret_2": ([1], 'ADMIN_TOKEN = "fake-admin-token-123"'),
 "xss_1": ([1], 'element.innerHTML = location.hash.slice(1);'),
 "xss_2": ([1], 'res.send("<h1>Hello " + req.query.name + "</h1>");'),
 "cmd_1": ([2], 'def ping(host):\n    os.system("ping " + host)'),
 "cmd_2": ([1], 'exec("convert " + req.query.file + " out.png");'),
 "eval_1": ([2], 'def calc(user_input):\n    return eval(user_input)'),
 "path_1": ([2], 'def read(name):\n    return open("/data/" + name).read()'),
 "off_1": ([2], 'function sum(a) { let s = 0;\n  for (let i = 0; i <= a.length; i++) s += a[i];\n  return s; }'),
 "off_2": ([2], 'def last(items):\n    return items[len(items)]'),
 "zero_1": ([2], 'def average(nums):\n    return sum(nums) / len(nums)'),
 "await_1": ([2], 'async function load(id) {\n  const user = fetchUser(id);\n  return user.name; }'),
 "assign_1": ([2], 'function isAdmin(user) {\n  if (user.role = "admin") return true;\n  return false; }'),
 "leak_1": ([2], 'def first_line(p):\n    f = open(p)\n    return f.readline()'),
 "default_1": ([1], 'def add_item(item, bucket=[]):\n    bucket.append(item)\n    return bucket'),
 "except_1": ([3], 'try:\n    save_order(order)\nexcept Exception:\n    pass'),
 "hash_1": ([2], 'def store(password):\n    db.save(hashlib.md5(password.encode()).hexdigest())'),
 "clean_1": ([], 'def add(a: int, b: int) -> int:\n    return a + b'),
 "clean_2": ([], 'cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))'),
 "clean_3": ([], 'const apiKey = process.env.API_KEY;'),
 "clean_4": ([], 'def average(nums):\n    if not nums:\n        return 0\n    return sum(nums) / len(nums)'),
 "clean_5": ([], 'element.textContent = userName;'),
 "clean_6": ([], 'def first_line(p):\n    with open(p) as f:\n        return f.readline()'),
 "clean_7": ([], 'const total = prices.reduce((s, p) => s + p, 0);'),
 "clean_8": ([], 'def add_item(item, bucket=None):\n    bucket = [] if bucket is None else bucket\n    bucket.append(item)\n    return bucket'),
 "clean_9": ([], 'const evens = numbers.filter(n => n % 2 === 0);'),
 "clean_10": ([], 'def full_name(first: str, last: str) -> str:\n    return f"{first} {last}"'),
}

os.makedirs("benchmark/cases", exist_ok=True)
for old in glob.glob("benchmark/cases/*.json"):
    os.remove(old)
for name, (bugs, code) in CASES.items():
    lines = code.split("\n")
    patch = f"@@ -0,0 +1,{len(lines)} @@\n" + "\n".join("+" + l for l in lines)
    ext = "py" if ("def " in code or "cursor." in code or "TOKEN" in code or "try:" in code) else "js"
    with open(f"benchmark/cases/{name}.json", "w") as f:
        json.dump({"file": f"app.{ext}", "patch": patch, "bug_lines": bugs}, f, indent=2)
print(len(CASES), "cases created")
