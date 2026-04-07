from django.db import models


class SiteSettings(models.Model):
    """Global site settings editable by owner"""
    notice_text = models.CharField(max_length=300, default="🎉 घरबसल्या IMPS/RTGS/NEFT + मोबाईल अॅप सुविधा! ग्राहक सेवा: 9404036354")
    email = models.EmailField(default="shreeadarshlokvikas@gmail.com")
    phone1 = models.CharField(max_length=15, default="9403044947")
    phone2 = models.CharField(max_length=15, default="9404036354")
    phone3 = models.CharField(max_length=15, default="9403038950")
    phone4 = models.CharField(max_length=15, default="9403038436")
    phone5 = models.CharField(max_length=15, default="9403038643")
    hero_title = models.CharField(max_length=200, default="प्रत्येक घरासाठी,\nघरातील प्रत्येकासाठी...")
    hero_subtitle = models.CharField(max_length=300, default="Shree Adarsh Lokvikas Nagari Sahakari Patsanstha Maryadit • Aurangabad")
    about_text = models.TextField(default="श्री आदर्श लोकविकास नागरी सहकारी पतसंस्था मर्या. ही छत्रपती संभाजीनगर (औरंगाबाद) येथे २०१५ पासून कार्यरत असून, प्रत्येक घरासाठी आणि घरातील प्रत्येक व्यक्तीसाठी आर्थिक सेवा पुरवते.")
    footer_text = models.CharField(max_length=200, default="© 2025 श्री आदर्श लोकविकास | छत्रपती संभाजीनगर (औरंगाबाद), महाराष्ट्र")

    class Meta:
        verbose_name = "साइट सेटिंग्ज"
        verbose_name_plural = "साइट सेटिंग्ज"

    def __str__(self):
        return "साइट सेटिंग्ज"

    def save(self, *args, **kwargs):
        # Singleton - only one record
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Stat(models.Model):
    """Homepage stats like members, branches, years"""
    icon = models.CharField(max_length=10, default="🏦")
    number = models.CharField(max_length=20, help_text="e.g. 5000+")
    label = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "आकडेवारी"
        verbose_name_plural = "आकडेवारी"

    def __str__(self):
        return f"{self.number} {self.label}"


class Service(models.Model):
    """Loan and deposit services"""
    CATEGORY_CHOICES = [
        ('loan', 'कर्ज योजना'),
        ('deposit', 'ठेव योजना'),
        ('digital', 'डिजिटल सेवा'),
    ]
    icon = models.CharField(max_length=10, default="🏦")
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='loan')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "सेवा"
        verbose_name_plural = "सेवा"

    def __str__(self):
        return self.title


class Scheme(models.Model):
    """Special schemes with interest rates"""
    icon = models.CharField(max_length=10, default="💰")
    title = models.CharField(max_length=200)
    description = models.TextField()
    interest_rate = models.CharField(max_length=50, blank=True, help_text="e.g. 8% p.a.")
    duration = models.CharField(max_length=100, blank=True, help_text="e.g. 1 वर्ष ते 5 वर्षे")
    min_amount = models.CharField(max_length=50, blank=True, help_text="e.g. ₹1000")
    highlight = models.BooleanField(default=False, help_text="विशेष योजना म्हणून दाखवा")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "योजना"
        verbose_name_plural = "योजना"

    def __str__(self):
        return self.title


class Branch(models.Model):
    """Bank branches"""
    icon = models.CharField(max_length=10, default="🏦")
    name = models.CharField(max_length=100)
    label = models.CharField(max_length=50, blank=True, help_text="e.g. मुख्य शाखा")
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=15)
    map_query = models.CharField(max_length=200, blank=True, help_text="Google Maps search query")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "शाखा"
        verbose_name_plural = "शाखा"

    def __str__(self):
        return self.name


class Announcement(models.Model):
    """News and announcements"""
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='announcements/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "घोषणा / बातमी"
        verbose_name_plural = "घोषणा / बातम्या"

    def __str__(self):
        return self.title


class TeamMember(models.Model):
    """Board / staff members"""
    ROLE_CHOICES = [
        ('chairman', 'अध्यक्ष'),
        ('vice_chairman', 'उपाध्यक्ष'),
        ('secretary', 'सचिव'),
        ('treasurer', 'खजिनदार'),
        ('director', 'संचालक'),
        ('staff', 'कर्मचारी'),
    ]
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='director')
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = "टीम सदस्य"
        verbose_name_plural = "टीम सदस्य"

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"


class ContactMessage(models.Model):
    """Enquiries from the contact form"""
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "संपर्क संदेश"
        verbose_name_plural = "संपर्क संदेश"

    def __str__(self):
        return f"{self.name} - {self.subject or 'No Subject'}"
