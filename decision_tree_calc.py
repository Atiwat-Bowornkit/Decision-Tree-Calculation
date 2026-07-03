#!/usr/bin/env python3
import math
import sys

# ANSI Colors for beautiful terminal output
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

def print_header(title):
    print(f"\n{BLUE}{BOLD}{'=' * 50}{RESET}")
    print(f"{CYAN}{BOLD}  {title}{RESET}")
    print(f"{BLUE}{BOLD}{'=' * 50}{RESET}")

def parse_input_counts(prompt_text):
    """
    Parses user input string into a list of integers (counts).
    Supports comma-separated or space-separated values.
    """
    while True:
        try:
            user_input = input(prompt_text).strip()
            if not user_input:
                print(f"{RED}ข้อผิดพลาด: กรุณากรอกตัวเลขอย่างน้อย 1 ค่า{RESET}")
                continue
            
            # Replace commas with spaces and split
            cleaned = user_input.replace(",", " ")
            parts = cleaned.split()
            
            counts = [int(p) for p in parts]
            
            if any(c < 0 for c in counts):
                print(f"{RED}ข้อผิดพลาด: จำนวนข้อมูลไม่สามารถติดลบได้{RESET}")
                continue
                
            if sum(counts) == 0:
                print(f"{RED}ข้อผิดพลาด: ผลรวมของข้อมูลต้องมากกว่า 0{RESET}")
                continue
                
            return counts
        except ValueError:
            print(f"{RED}ข้อผิดพลาด: กรุณากรอกตัวเลขจำนวนเต็มที่ถูกต้อง (เช่น 9, 5 หรือ 9 5){RESET}")

def entropy_details(counts):
    """
    Calculates entropy and returns the value, a step-by-step list, and total.
    """
    total = sum(counts)
    entropy = 0.0
    steps = []
    
    steps.append(f"จำนวนข้อมูลรวม (N) = {total}")
    prob_strs = []
    calc_strs = []
    
    for i, c in enumerate(counts):
        p = c / total
        prob_strs.append(f"p_{i+1} = {c}/{total} = {p:.4f}")
        if p > 0:
            term = p * math.log2(p)
            entropy -= term
            calc_strs.append(f"({p:.4f} * log2({p:.4f}))")
        else:
            calc_strs.append("0")
            
    steps.append("สัดส่วนความน่าจะเป็น (Probability):")
    for p_str in prob_strs:
        steps.append("  - " + p_str)
        
    formula = "Entropy = - [ " + " + ".join(calc_strs) + " ]"
    steps.append(f"แทนค่าสูตร:\n  {formula}")
    
    log_eval_strs = []
    for i, c in enumerate(counts):
        p = c / total
        if p > 0:
            log_eval_strs.append(f"({p:.4f} * {math.log2(p):.4f})")
        else:
            log_eval_strs.append("0")
    
    steps.append(f"  = - [ " + " + ".join(log_eval_strs) + " ]")
    
    term_vals = []
    for c in counts:
        p = c / total
        term_vals.append(f"({(p * math.log2(p)):.4f})" if p > 0 else "0")
    
    steps.append(f"  = - [ " + " + ".join(term_vals) + " ]")
    steps.append(f"  = {entropy:.4f}")
    
    return entropy, steps

def gini_details(counts):
    """
    Calculates Gini Impurity and returns the value, a step-by-step list.
    """
    total = sum(counts)
    gini = 1.0
    steps = []
    
    steps.append(f"จำนวนข้อมูลรวม (N) = {total}")
    prob_strs = []
    calc_strs = []
    
    for i, c in enumerate(counts):
        p = c / total
        prob_strs.append(f"p_{i+1} = {c}/{total} = {p:.4f}")
        gini -= p**2
        calc_strs.append(f"({p:.4f})^2")
        
    steps.append("สัดส่วนความน่าจะเป็น (Probability):")
    for p_str in prob_strs:
        steps.append("  - " + p_str)
        
    formula = "Gini = 1 - [ " + " + ".join(calc_strs) + " ]"
    steps.append(f"แทนค่าสูตร:\n  {formula}")
    
    squared_vals = [f"{(c/total)**2:.4f}" for c in counts]
    steps.append(f"  = 1 - [ " + " + ".join(squared_vals) + " ]")
    steps.append(f"  = 1 - {sum((c/total)**2 for c in counts):.4f}")
    steps.append(f"  = {gini:.4f}")
    
    return gini, steps

def run_entropy():
    print_header("คำนวณ Entropy (เอนโทรปี)")
    print(f"{YELLOW}สูตร: H(S) = - Σ (p_i * log2(p_i)){RESET}")
    print("กรอกจำนวนข้อมูลของแต่ละคลาส แยกกันด้วยเว้นวรรคหรือเครื่องหมายจุลภาค (เช่น 9, 5 หรือ 9 5)")
    counts = parse_input_counts(f"{BOLD}กรอกจำนวนข้อมูล (Class Counts): {RESET}")
    
    val, steps = entropy_details(counts)
    
    print(f"\n{GREEN}{BOLD}--- ขั้นตอนการคำนวณ ---{RESET}")
    for step in steps:
        print(step)
    print(f"{GREEN}{BOLD}-----------------------{RESET}")
    print(f"{BOLD}ผลลัพธ์ Entropy = {val:.4f}{RESET}\n")

def run_gini():
    print_header("คำนวณ Gini Impurity (ดัชนีจินี)")
    print(f"{YELLOW}สูตร: Gini(S) = 1 - Σ (p_i^2){RESET}")
    print("กรอกจำนวนข้อมูลของแต่ละคลาส แยกกันด้วยเว้นวรรคหรือเครื่องหมายจุลภาค (เช่น 9, 5 หรือ 9 5)")
    counts = parse_input_counts(f"{BOLD}กรอกจำนวนข้อมูล (Class Counts): {RESET}")
    
    val, steps = gini_details(counts)
    
    print(f"\n{GREEN}{BOLD}--- ขั้นตอนการคำนวณ ---{RESET}")
    for step in steps:
        print(step)
    print(f"{GREEN}{BOLD}-----------------------{RESET}")
    print(f"{BOLD}ผลลัพธ์ Gini Impurity = {val:.4f}{RESET}\n")

def run_split():
    print_header("คำนวณข้อมูลการแตกกิ่ง (Split Evaluation)")
    print(f"{YELLOW}คำนวณ Information Gain, Split Information, Gain Ratio และ Gini Gain{RESET}")
    
    print("\n[ขั้นตอนที่ 1: ข้อมูลที่โหนดแม่ (Parent Node)]")
    parent_counts = parse_input_counts(f"{BOLD}กรอกจำนวนข้อมูลของโหนดแม่ (เช่น 9, 5): {RESET}")
    parent_total = sum(parent_counts)
    
    # Calculate Parent metrics
    parent_entropy, _ = entropy_details(parent_counts)
    parent_gini, _ = gini_details(parent_counts)
    
    print(f"\n{CYAN}ผลลัพธ์โหนดแม่:{RESET}")
    print(f"  - Entropy(Parent) = {parent_entropy:.4f}")
    print(f"  - Gini(Parent) = {parent_gini:.4f}")
    
    print("\n[ขั้นตอนที่ 2: ข้อมูลที่โหนดลูก (Children Nodes)]")
    while True:
        try:
            num_children_str = input(f"{BOLD}ต้องการแบ่งออกเป็นกี่โหนดลูก? (เช่น 2 โหนด): {RESET}").strip()
            num_children = int(num_children_str)
            if num_children < 2:
                print(f"{RED}ข้อผิดพลาด: การแตกกิ่งต้องมีโหนดลูกอย่างน้อย 2 โหนด{RESET}")
                continue
            break
        except ValueError:
            print(f"{RED}ข้อผิดพลาด: กรุณากรอกตัวเลขจำนวนเต็ม{RESET}")
            
    children_counts_list = []
    for i in range(num_children):
        print(f"\n -> โหนดลูกที่ {i+1}:")
        c_counts = parse_input_counts(f"   กรอกจำนวนข้อมูลของโหนดลูกที่ {i+1} (เช่น 6, 2): ")
        children_counts_list.append(c_counts)
        
    children_totals = [sum(c) for c in children_counts_list]
    total_children_sum = sum(children_totals)
    
    if total_children_sum != parent_total:
        print(f"\n{RED}ข้อสังเกต: ผลรวมข้อมูลของโหนดลูก ({total_children_sum}) ไม่เท่ากับโหนดแม่ ({parent_total})")
        confirm = input("ต้องการดำเนินงานต่อหรือไม่? (y/n): ").strip().lower()
        if confirm != 'y':
            print("ยกเลิกการคำนวณ")
            return

    # Calculate Children metrics and weighted values
    weighted_entropy_sum = 0.0
    weighted_gini_sum = 0.0
    split_info = 0.0
    
    print(f"\n{GREEN}{BOLD}--- ขั้นตอนการคำนวณสำหรับการแตกกิ่ง ---{RESET}")
    print(f"โหนดแม่ (Parent) มีข้อมูล N = {parent_total}")
    
    children_entropies = []
    children_ginis = []
    
    for i, c_counts in enumerate(children_counts_list):
        n_c = children_totals[i]
        weight = n_c / parent_total
        c_entropy, _ = entropy_details(c_counts)
        c_gini, _ = gini_details(c_counts)
        
        children_entropies.append(c_entropy)
        children_ginis.append(c_gini)
        
        weighted_entropy = weight * c_entropy
        weighted_gini = weight * c_gini
        weighted_entropy_sum += weighted_entropy
        weighted_gini_sum += weighted_gini
        
        # Split Info calculation term
        if weight > 0:
            split_info -= weight * math.log2(weight)
            
        print(f"\nโหนดลูกที่ {i+1} (N_{i+1} = {n_c}, น้ำหนัก w_{i+1} = {n_c}/{parent_total} = {weight:.4f}):")
        print(f"  - ข้อมูลคลาส: {c_counts}")
        print(f"  - Entropy = {c_entropy:.4f} (ถ่วงน้ำหนัก = {weighted_entropy:.4f})")
        print(f"  - Gini = {c_gini:.4f} (ถ่วงน้ำหนัก = {weighted_gini:.4f})")

    # 1. Information Gain
    ig = parent_entropy - weighted_entropy_sum
    
    # 2. Gini Gain (Gini Reduction)
    gini_gain = parent_gini - weighted_gini_sum
    
    # 3. Gain Ratio
    # If split_info is 0, we can't divide
    gain_ratio = ig / split_info if split_info > 0 else 0.0

    print(f"\n{GREEN}{BOLD}--- สรุปผลการประเมินการแตกโหนด ---{RESET}")
    
    # 1. Information Gain Step
    print(f"{BOLD}1. Information Gain (เอนโทรปีที่ลดลง){RESET}")
    print(f"   สูตร: IG = Entropy(Parent) - Σ ( (N_child / N_parent) * Entropy(Child) )")
    weighted_entropy_terms = [f"({children_totals[i]}/{parent_total} * {children_entropies[i]:.4f})" for i in range(num_children)]
    print(f"   IG = {parent_entropy:.4f} - [ " + " + ".join(weighted_entropy_terms) + " ]")
    print(f"      = {parent_entropy:.4f} - {weighted_entropy_sum:.4f}")
    print(f"      = {BLUE}{BOLD}{ig:.4f}{RESET}")
    
    # 2. Split Information Step
    print(f"\n{BOLD}2. Split Information (ความยากในการแบ่งโหนด ใช้สำหรับ Gain Ratio){RESET}")
    print(f"   สูตร: SplitInfo = - Σ ( (N_child / N_parent) * log2(N_child / N_parent) )")
    split_info_terms = [f"- ({children_totals[i]}/{parent_total} * log2({children_totals[i]}/{parent_total}))" for i in range(num_children)]
    print(f"   SplitInfo = " + " + ".join(split_info_terms))
    split_info_vals = [f"- ({(children_totals[i]/parent_total):.4f} * {math.log2(children_totals[i]/parent_total):.4f})" if children_totals[i]>0 else "0" for i in range(num_children)]
    print(f"             = " + " + ".join(split_info_vals))
    print(f"             = {split_info:.4f}")
    
    # 3. Gain Ratio Step
    print(f"\n{BOLD}3. Gain Ratio (อัตราส่วนการได้รับประโยชน์){RESET}")
    print(f"   สูตร: Gain Ratio = Information Gain / Split Information")
    if split_info > 0:
        print(f"   Gain Ratio = {ig:.4f} / {split_info:.4f}")
        print(f"              = {BLUE}{BOLD}{gain_ratio:.4f}{RESET}")
    else:
        print(f"   Gain Ratio = {ig:.4f} / 0.0 (ไม่สามารถคำนวณได้เนื่องจากแบ่งได้โหนดเดียวหรือน้ำหนักเต็ม)")
        print(f"              = {BLUE}{BOLD}N/A{RESET}")
        
    # 4. Gini Gain Step
    print(f"\n{BOLD}4. Gini Gain (ค่าความไม่บริสุทธิ์ของจินีที่ลดลง - นิยมใช้ใน CART){RESET}")
    print(f"   สูตร: Gini Gain = Gini(Parent) - Σ ( (N_child / N_parent) * Gini(Child) )")
    weighted_gini_terms = [f"({children_totals[i]}/{parent_total} * {children_ginis[i]:.4f})" for i in range(num_children)]
    print(f"   Gini Gain = {parent_gini:.4f} - [ " + " + ".join(weighted_gini_terms) + " ]")
    print(f"             = {parent_gini:.4f} - {weighted_gini_sum:.4f}")
    print(f"             = {BLUE}{BOLD}{gini_gain:.4f}{RESET}")
    print(f"{GREEN}{BOLD}{'-' * 38}{RESET}\n")

def main():
    while True:
        print(f"\n{CYAN}{BOLD}=== โปรแกรมคำนวณ Decision Tree Metrics (Python CLI) ==={RESET}")
        print("1. คำนวณ Entropy (เอนโทรปี)")
        print("2. คำนวณ Gini Impurity (ดัชนีจินี)")
        print("3. คำนวณ Split Evaluation (Information Gain, Gain Ratio, Gini Gain)")
        print("4. ออกจากโปรแกรม")
        
        choice = input(f"{BOLD}กรุณาเลือกเมนู (1-4): {RESET}").strip()
        
        if choice == "1":
            run_entropy()
        elif choice == "2":
            run_gini()
        elif choice == "3":
            run_split()
        elif choice == "4":
            print(f"\n{GREEN}ขอบคุณที่ใช้งานโปรแกรมคำนวณ! สวัสดีครับ/ค่ะ{RESET}")
            sys.exit(0)
        else:
            print(f"{RED}ข้อผิดพลาด: เมนูไม่ถูกต้อง กรุณาเลือก 1-4{RESET}")

if __name__ == "__main__":
    main()
