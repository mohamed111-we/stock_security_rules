# Odoo 18: Stock Access Control (Restrict Create & Edit)

A custom Odoo 18 module designed to restrict user access to critical management buttons within the **Stock on Hand Report** (`product.product` stock tree view). It dynamically controls the visibility of the **"Create" (جديد)** button and the **"Edit" (القلم)** icon based on custom security groups.

---

## 🚀 Features

* 🔐 **Custom Security Group:** Introduces a new security group `Stock Hand Editor` under the Inventory Operations category.
* 🛠️ **Dynamic View Modification:** Utilizes Odoo's native `get_view()` method to dynamically strip `create` and `edit` privileges for unauthorized users.
* 🎯 **Targeted Restriction:** Specifically targets the stock report view (`stock.product_product_stock_tree`) without affecting standard product lists across other modules (like Sales or Purchase).
* 🔄 **Action Button Hiding:** Standard view inheritance (`xpath`) used to completely hide inventory adjustment action buttons for non-permitted users.


## 💼 الوصف باللغة العربية (Arabic Description)

موديول مخصص لنظام **Odoo 18** للتحكم في صلاحيات الوصول داخل **تقرير المخزون المتاح (Stock on Hand Report)**. 

### المميزات:
* إضافة مجموعة صلاحيات جديدة (Security Group) باسم **محرر المخزون المتاح**.
* إخفاء زر **"جديد" (Create)** وأيقونة **"القلم" (Edit)** ديناميكياً من واجهة تقرير المخزون للمستخدمين غير المصرح لهم.
* حصر التعديل على شاشة تقرير المخزون فقط لضمان عدم تأثر الشاشات الأخرى في النظام (مثل المبيعات والمشتريات).
