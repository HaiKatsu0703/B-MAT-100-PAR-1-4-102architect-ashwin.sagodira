#!/usr/bin/env python3
from tkinter import*
import math
import sys

def vector(x, y):
    return(x, y)

def translation(a, v):
    res = (a[0] + v[0], a[1] + v[1])
    return res

def scaling(a, v):
    res = (a[0] * v[0], a[1] * v[1])
    return res

def rotation(a, r):
    res = (round(a[0] * math.cos(r) + a[1] * -math.sin((r))), round(a[0] * math.sin(r) + a[1] * math.cos(r)))
    return res

def reflection(a, r):
    res = (a[0] * math.cos(2 * r) + a[1] * math.sin(2 * r), a[0] * math.cos(2 * r) + a[1] * math.sin(2 * r))
    return res

def matrix(a, x, y, v):
    first = (a[0] * x[0] + a[1] * x[1] + a[2] * x[2])
    second = (a[0] * y[0] + a[1] * y[1] + a[2] * y[2])
    third = (a[0] * v[0] + a[1] * v[1] + a[2] * v[2])
    res = (first, second, third)
    return res

def mult_2_matrix(a, x, y, v):
    first = (a[0] * y[0] + a[1] * y[1] + a[2] * y[2])
    second = (a[0] * v[0] + a[1] * v[1] + a[2] * v[2])
    mat1 = (x[0] * y[0] + x[1] * y[1] + x[2] * y[2])
    mat2 = (x[0] * v[0] + x[1] * v[1] + x[2] * v[2])
    res1 = (first, second)
    res2 = (mat1, mat2)
    return res1, res2


def Trans(ax, ay, t, vx, vy):
    a = vector(ax, ay)
    v = vector(vx, vy)
    res = (translation(a, v))
    print("1.00    0.00    " + "%.2f" % vx)
    print("0.00    1.00    " + "%.2f" % vy)
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def Scal(ax, ay, t, vx, vy):
    a = vector(ax, ay)
    v = vector(vx, vy)
    res = (scaling(a, v))
    print("%.2f" % vx + "    0.00    0.00")
    print("0.00    " + "%.2f" % vy + "    0.00")
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def Rot(ax, ay, t, r):
    a = vector(ax, ay)
    res = (rotation(a, r))
    print("%.2f" % round(math.cos(r)) + "    %.2f" % round(-math.sin(r)) + "    0.00")
    print("%.2f" % round(math.sin(r)) + "    %.2f" % round(math.cos(r)) + "    0.00")
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def Ref(ax, ay, t, r):
    a = vector(ax, ay)
    res = (reflection(a, r))
    print("%.2f" % math.degrees(math.cos(2 * r)) + "    %.2f" % math.degrees(math.sin(2*r)) + "    0.00")
    print("%.2f" % math.degrees(math.sin(2*r)) + "    %.2f" % math.degrees(-math.cos(2*r)) + "    0.00")
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def main(args):
    if args[3] == "-t":
        print("Translation along vector (" + args[4] + ", " + args[5] + ")")
        Trans(int(args[1]), int(args[2]), args[3], int(args[4]), int(args[5]))
    if args[3] == "-z":
        print("Scaling by factors " + args[4] +  " and " + args[5])
        Scal(int(args[1]), int(args[2]), args[3], int(args[4]), int(args[5]))
    if args[3] == "-r":
        print("Rotation by a " + args[4] + " degree angle")
        Rot(int(args[1]), int(args[2]), args[3], int(args[4]))
    if args[3] == "-s":
        print("Reflection over an axis with an inclination angle of " + args[4] + " degrees")
        Ref(int(args[1]), int(args[2]), args[3], int(args[4]))


args = sys.argv
main(args)