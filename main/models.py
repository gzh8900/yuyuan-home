from django.db import models

class Contract(models.Model):
    contact = models.CharField("联系人", max_length=50)
    phone = models.CharField("联系电话", max_length=30)
    company = models.CharField("公司/品牌", max_length=100, blank=True, default="")
    project_type = models.CharField("项目类型", max_length=50, blank=True, default="")
    quantity = models.CharField("预计数量", max_length=50, blank=True, default="")
    city = models.CharField("交付城市", max_length=50)
    budget = models.CharField("预算区间", max_length=50, blank=True, default="")
    remark = models.TextField("需求说明", blank=True, default="")
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        db_table = "contract"
        verbose_name = "询价单"
        verbose_name_plural = "询价单"

    def __str__(self):
        return f"{self.contact} - {self.phone}"
