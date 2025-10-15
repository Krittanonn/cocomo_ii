import os
from jinja2 import Environment, FileSystemLoader

# --- 1. Function นับ LOC ---
def count_loc(path, extensions=(".php", ".blade.php"), exclude_dirs=("venv","vendor","node_modules","public","storage","__pycache__","third-party")):
    total = 0
    modules = {}
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        module_name = os.path.basename(root)
        loc = 0
        for f in files:
            if f.endswith(extensions):
                try:
                    with open(os.path.join(root,f), encoding="utf-8", errors="ignore") as file:
                        loc += sum(1 for line in file if line.strip())
                except:
                    pass
        if loc > 0:
            modules[module_name] = loc
        total += loc
    return total, modules

# --- 2. Project Info ---
project_path = r"C:\xampp\htdocs\hrm-system"
size_loc, modules_loc = count_loc(project_path)
size_kloc = size_loc / 1000

# --- 3. Scale Factors ---
scale_factors = {"PREC":3,"FLEX":3,"RESL":3,"TEAM":3,"PMAT":2}
scale_desc = {
    "PREC":"ความประสบการณ์ก่อนหน้าโปรเจกต์ (Previous Experience)",
    "FLEX":"ความยืดหยุ่นของข้อกำหนด",
    "RESL":"ความสามารถในการแก้ปัญหา",
    "TEAM":"ความสามารถของทีม",
    "PMAT":"ความสามารถทางกระบวนการ"
}
B = 0.91
E = B + 0.01 * sum(scale_factors.values())

# --- 4. Cost Drivers ---
cost_drivers = {
    "RELY":1.0, "DATA":0.85, "CPLX":0.9, "RUSE":1.1,
    "DOCU":1.0, "TIME":1.0, "STOR":1.0, "PVOL":1.0,
    "ACAP":0.9, "PCAP":0.9, "AEXP":0.9, "PEXP":0.9,
    "LTEX":1.0, "TOOL":1.1, "SITE":1.0, "SCED":0.8
}
cost_desc = {
    "RELY":"ความน่าเชื่อถือของซอฟต์แวร์",
    "DATA":"ความซับซ้อนของข้อมูล",
    "CPLX":"ความซับซ้อนของโปรเจกต์",
    "RUSE":"การนำโค้ดกลับมาใช้ซ้ำ",
    "DOCU":"เอกสาร",
    "TIME":"เวลาประมวลผล",
    "STOR":"พื้นที่จัดเก็บ",
    "PVOL":"ปริมาณฐานข้อมูล",
    "ACAP":"ความสามารถของนักพัฒนา",
    "PCAP":"ความสามารถของผู้จัดการ",
    "AEXP":"ประสบการณ์ของนักพัฒนา",
    "PEXP":"ประสบการณ์ของผู้จัดการ",
    "LTEX":"การใช้เครื่องมือ",
    "TOOL":"เครื่องมือซอฟต์แวร์",
    "SITE":"สถานที่ทำงาน",
    "SCED":"ตารางเวลา"
}

prod_cd = 1
for cd in cost_drivers.values():
    prod_cd *= cd

# --- 5. Effort ---
A = 2.94
effort_pm = A * (size_kloc ** E) * prod_cd

# --- 6. Schedule ---
SE = 0.28 + 0.2 * (E - B)
time_months = 3.67 * (effort_pm ** SE)

# --- 7. Team & Cost ---
team_size = effort_pm / time_months
cost_per_pm = 15000  # THB
total_cost = effort_pm * cost_per_pm

# --- 8. Prepare Template ---
env = Environment(loader=FileSystemLoader("."))
template = env.get_template("template.html")
html_out = template.render(
    project_path=project_path,
    size_loc=size_loc,
    size_kloc=f"{size_kloc:.2f}",
    modules_loc=modules_loc,
    scale_factors=scale_factors,
    scale_desc=scale_desc,
    cost_drivers=cost_drivers,
    cost_desc=cost_desc,
    E=f"{E:.3f}",
    effort_pm=f"{effort_pm:.2f}",
    time_months=f"{time_months:.2f}",
    team_size=f"{team_size:.2f}",
    total_cost=f"{total_cost:,.2f} THB"
)
with open("cocomo_report.html","w",encoding="utf-8") as f:
    f.write(html_out)
print("Report generated: cocomo_report.html")
