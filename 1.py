# # 1-topshiriq. Bemor hayotiy ko‘rsatkichlarini kuzatish
# lst=[4200,4800,4750,4900,5000,6000,3000,6300]
# meyoridan_yuqori=[]
# meyorida=[]
# sum=0
# for i in lst:
#     if i <4900:
#         meyorida.append(i)
#     else:
#         meyoridan_yuqori.append(i)
#         sum+=1
# print(f"Yurak urish korsatkichlari meyorida: {meyorida}\nYurak urish korsatkichlari meyoridan yuqori: {meyoridan_yuqori}\nXavfli holatlar soni: {sum}")
from idlelib.colorizer import prog_group_name_to_tag

# 2.Shifoxona qabul jadvali
# qabul = {
#     "09:00": "Ali",
#     "10:00": "Sara"
# }
# ish_vaqti = ["09:00", "10:00", "11:00", "12:00", "13:00"]
# bosh_vaqtlar = []
# for vaqt in ish_vaqti:
#     if vaqt not in qabul:
#         bosh_vaqtlar.append(vaqt)
# print("Bo‘sh vaqtlar:")
# for i in bosh_vaqtlar:
#     print(i)
#
# yangi_vaqt = input("Qabul vaqtini kiriting: ")
# yangi_ism = input("Bemor ismini kiriting: ")
#
# if yangi_vaqt in qabul:
#     print("Bu vaqt band")
# else:
#     qabul[yangi_vaqt] = yangi_ism
#     print("Qabul qo‘shildi")
#
# print("Yakuniy jadval:")
# for vaqt in sorted(qabul):
#     print(vaqt, "-", qabul[vaqt])


# 3 Yol harakati sensorlari tahlili
# lst = [60, 70, 55, 102, 55,97,105]
# print("eng tigiz soat",max(lst))
# ortacha=int(sum(lst)/len(lst))
# print("Ortacha avtomobil soni: ",ortacha)


# 4 Avtobus yonalishi masofasi
# lst=[2,3,4,2,6,9,3,5,6,3,1]
# print(f"Umumiy shaharlar orasidagi masofa {sum(lst)} km")


# 5 Sportchi mashgulot yuklamasi
# lst=[90,250,80,240,65,120,60]
# meyor=90
# ortiqcha_yuklama=[]
# for i in range(len(lst)):
#     if lst[i]>meyor:
#         ortiqcha_yuklama.append(i+1)
# print("Haddan tashqari mashgulot bolgan kunlar: ",ortiqcha_yuklama)
# jami=0
# for j in lst:
#     jami+=j
# ortacha=jami/len(lst)
# if ortacha>meyor:
#     print("Dam olish kuni: ")
# else:
#     print("Meyorida")


# 6 Turnir natijalari reytingi
# oyinchilar = [
#     {"ism": "Afzalbek", "ball": 95},
#     {"ism": "Salim", "ball": 92},
#     {"ism": "Hasan", "ball": 78},
#     {"ism": "Mamud", "ball": 90}
# ]
# oyinchilar=sorted(oyinchilar,key=lambda x: x["ball"])
# print(oyinchilar)


# 7 Hosildorlikni kuzatish
# lst=[120,80,90,130,65,75,150]
# min_hosil=lst[0]
# kun=1
# for i in range(len(lst)):
#     if lst[i]<min_hosil:
#         min_hosil=lst[i]
#         kun=i+1
# print(f"Eng kam hosil olingan kun {kun}-kun")
# sum=0
# for i in lst:
#     sum+=i
# print("HAftalik umumiy hosil",sum)


# 8 Suv sarfini nazorat qilish
# import json
# meyor = 150
# with open("suv.json", "r") as file:
#     suv_sarfi = json.load(file)
# print("Me’yordan ortiq suv sarflangan holatlar:")
# holatlar = []
# for i in range(len(suv_sarfi)):
#     if suv_sarfi[i] > meyor:
#         holatlar.append(i + 1)
#         print(f"{i + 1}-holat {suv_sarfi[i]} litr")
# if not holatlar:
#     print("Bunday holat yo‘q")
# print("Jami ortiqcha holatlar soni:", len(holatlar))



# 9 IJTIMOIY TARMOQLAR VA RAQAMLI PLATFORMALAR
# layk=[120000,453000,35000,127000,300000]
# sum=0
# for i in layk:
#     sum+=i
# ortacha=sum/len(layk)
# print(ortacha)
# eng_mashurlar=[]
# for j in layk:
#     if j>100000:
#         eng_mashurlar.append(j)
# print("Eng mashhur postlar layk boyicha",eng_mashurlar)



# 10 Kontentni moderatsiya qilish
# lst = [
#     "Bu juda yaxshi post",
#     "Bu umuman yomon va bema'ni",
#     "Rahmat foydali ma'lumot",
#     "Bu aldov va yomon ish"
# ]
# taqiqlangan = ["yomon", "aldov"]
# toza_izohlar = []
# for i in lst:
#     topildi = False
#     for j in taqiqlangan:
#         if j in i.lower():
#             topildi = True
#             break
#     if not topildi:
#         toza_izohlar.append(i)
# print("Qolgan izohlar:")
# for i in toza_izohlar:
#     print(i)




