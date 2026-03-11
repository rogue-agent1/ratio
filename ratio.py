#!/usr/bin/env python3
"""ratio - Calculate and simplify ratios. Zero deps."""
import sys,math
def main():
    if len(sys.argv)<3:print('Usage: ratio.py <a> <b> [--simplify]');sys.exit(1)
    a,b=float(sys.argv[1]),float(sys.argv[2])
    print(f'Ratio: {a}:{b}')
    print(f'Decimal: {a/b:.6f}')
    print(f'Percentage: {a/b*100:.2f}%')
    if a==int(a) and b==int(b):
        g=math.gcd(int(a),int(b))
        print(f'Simplified: {int(a)//g}:{int(b)//g}')
if __name__=='__main__':main()
