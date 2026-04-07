from django.db import models
from django.utils import timezone


class Branch(models.Model):
    name = models.CharField(max_length=200, verbose_name="शाखेचे नाव")
    name_en = models.CharField(max_length=200, verbose_name="Branch Name (English)", blank=True)
    address = models.TextField(verbose_name="पत्ता")
    phone = models.CharField(max_length=15, verbose_name="फोन नंबर")
    is_main = models.BooleanField(default=False, verbose_name="मुख्य शाखा?")
    is_active = models.BooleanField(default=True, verbose_name="सक्रिय?")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "शाखा"
        verbose_name_plural = "शाखा"
        ordering = ['-is_main', 'name']


class LoanScheme(models.Model):
    SCHEME_TYPES = [
        ('loan', 'कर्ज योजना'),
        ('deposit', 'ठेव योजना'),
    ]
    name = models.CharField(max_length=300, verbose_name="योजनेचे नाव")
    scheme_type = models.CharField(max_length=20, choices=SCHEME_TYPES, verbose_name="प्रकार")
    icon = models.CharField(max_length=10, default='🏦', verbose_name="आयकॉन (Emoji)")
    description = models.TextField(verbose_name="वर्णन")
    interest_rate = models.CharField(max_length=50, blank=True, verbose_name="व्याज दर")
    duration = models.CharField(max_length=100, blank=True, verbose_name="कालावधी")
    min_amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, verbose_name="किमान रक्कम (₹)")
    max_amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, verbose_name="कमाल रक्कम (₹)")
    is_featured = models.BooleanField(default=False, verbose_name="विशेष योजना?")
    is_active = models.BooleanField(default=True, verbose_name="सक्रिय?")
    order = models.PositiveIntegerField(default=0, verbose_name="क्रम")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "योजना"
        verbose_name_plural = "योजना"
        ordering = ['order', 'name']


class Notice(models.Model):
    title = models.CharField(max_length=500, verbose_name="सूचना शीर्षक")
    content = models.TextField(blank=True, verbose_name="तपशील")
    is_active = models.BooleanField(default=True, verbose_name="सक्रिय?")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "सूचना"
        verbose_name_plural = "सूचना"
        ordering = ['-created_at']


class ContactEnquiry(models.Model):
    STATUS_CHOICES = [
        ('new', 'नवीन'),
        ('read', 'वाचले'),
        ('replied', 'उत्तर दिले'),
        ('closed', 'बंद'),
    ]
    SUBJECT_CHOICES = [
        ('account', 'खाते उघडणे'),
        ('loan', 'कर्ज चौकशी'),
        ('scheme', 'योजना माहिती'),
        ('other', 'इतर'),
    ]
    name = models.CharField(max_length=200, verbose_name="नाव")
    mobile = models.CharField(max_length=15, verbose_name="मोबाईल")
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES, blank=True, verbose_name="विषय")
    message = models.TextField(verbose_name="संदेश")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="स्थिती")
    admin_note = models.TextField(blank=True, verbose_name="Admin नोट")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.mobile}"

    class Meta:
        verbose_name = "चौकशी"
        verbose_name_plural = "चौकशी"
        ordering = ['-created_at']


class SiteSettings(models.Model):
    notice_text = models.CharField(max_length=500, default='घरबसल्या IMPS/RTGS/NEFT + मोबाईल अॅप सुविधा! ग्राहक सेवा: 9404036354', verbose_name="नोटीस बार मजकूर")
    customer_service_phone = models.CharField(max_length=15, default='9404036354', verbose_name="ग्राहक सेवा फोन")
    email = models.EmailField(default='shreeadarshlokvikas@gmail.com', verbose_name="ईमेल")
    address = models.TextField(default='माऊली कॉम्प्लेक्स, जवाहर कॉलनी रोड, विष्णुनगर, छत्रपती संभाजीनगर', verbose_name="मुख्य पत्ता")
    office_hours = models.CharField(max_length=200, default='सोमवार ते शनिवार: सकाळी ९:३० ते संध्याकाळी ५:३०', verbose_name="कार्यालय वेळ")
    tagline = models.CharField(max_length=300, default='प्रत्येक घरासाठी, घरातील प्रत्येकासाठी...', verbose_name="टॅगलाईन")

    def __str__(self):
        return "साइट सेटिंग्स"

    class Meta:
        verbose_name = "साइट सेटिंग्स"
        verbose_name_plural = "साइट सेटिंग्स"

    def save(self, *args, **kwargs):
        # Only one settings instance
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class GalleryImage(models.Model):
    title = models.CharField(max_length=200, verbose_name="शीर्षक")
    image = models.ImageField(upload_to='gallery/', verbose_name="फोटो")
    is_active = models.BooleanField(default=True, verbose_name="सक्रिय?")
    order = models.PositiveIntegerField(default=0, verbose_name="क्रम")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "गॅलरी फोटो"
        verbose_name_plural = "गॅलरी"
        ordering = ['order', '-created_at']
