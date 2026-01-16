
from django.db import models
from django.utils import timezone


class Complaint(models.Model):
  
    CATEGORY_CHOICES = [
        ('Quality', 'Quality'),
        ('Commercial', 'Commercial'),
        ('Others', 'Others'),
    ]
    

    QUALITY_SUBCATEGORY_CHOICES = [
        ('Shade Mismatch', 'Shade Mismatch'),
        ('Gloss mismatch', 'Gloss mismatch'),
        ('Shade + Gloss Mismatch', 'Shade + Gloss Mismatch'),
        ('Paint splitting', 'Paint splitting'),
        ('others', 'others'),
    ]
    

    COMMERCIAL_SUBCATEGORY_CHOICES = [
        ('Invoice', 'Invoice'),
        ('Delivery Issue', 'Delivery Issue'),
    ]
    
    # Others SubCategories
    OTHERS_SUBCATEGORY_CHOICES = [
        ('Other', 'Other'),
    ]
    
    # Priority choices
    PRIORITY_CHOICES = [
        ('Normal', 'Normal'),
        ('Urgent', 'Urgent'),
        ('Most Urgent', 'Most Urgent'),
    ]
    
    # Type choices
    TYPE_CHOICES = [
        ('New', 'New'),
        ('Existing', 'Existing'),
    ]
    
    # Status choices - Workflow-based
    STATUS_CHOICES = [
        ('Submitted to R&D', 'Submitted to R&D'),
        ('Response awaited from R&D', 'Response awaited from R&D'),
        ('Response awaited from Sales Team', 'Response awaited from Sales Team'),
        ('Closed', 'Closed'),
    ]
    
    # Model Fields
    case_no = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
        blank=True,  # Allow empty, will auto-generate
        null=True,
        help_text="Unique case identifier (auto-generated if empty)"
    )
    
    case_date = models.DateField(
        db_index=True,
        help_text="Date of case (defaults to current date)"
    )
    
    property_name = models.CharField(
        max_length=200,
        help_text="Property name (dropdown)"
    )
    
    invoice_no = models.CharField(
        max_length=100,
        db_index=True,
        help_text="Invoice name (dropdown, mandatory)"
    )
    
    shade = models.CharField(
        max_length=100,
        blank=True,
        help_text="Shade info (dropdown - only shades from invoices)"
    )
    
    line_item = models.CharField(
        max_length=100,
        blank=True,
        help_text="Invoice line item (auto-fetched from selected invoice)"
    )
    
    mfd = models.CharField(
        max_length=50,
        blank=False,  # Mandatory field
        help_text="MFD (Batch number) - Fetched from SAP, Mandatory"
    )
    
    branch = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Branch (auto-fetched based on order placed branch)"
    )
    
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Quality',
        db_index=True,
        help_text="Complaint Category"
    )
    
    sub_category = models.CharField(
        max_length=50,
        db_index=True,
        help_text="Sub category (dynamic based on main category)"
    )
    
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='Normal',
        db_index=True,
        help_text="Complaint Priority (Mandatory)"
    )
    
    details = models.TextField(
        help_text="Complaint Details (Text Area, Mandatory)"
    )
    
    type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default='New',
        db_index=True,
        help_text="Case Type"
    )
    
    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='Submitted to R&D',
        db_index=True,
        help_text="Status (Workflow-based)"
    )
    
    # Auto timestamps - Django automatically manage karega
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        help_text="Record create hone ka time"
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Record update hone ka time"
    )
    
    class Meta:
       
        # Database table ka naam
        db_table = 'complaints'
        
        # Default ordering - newest first
        ordering = ['-case_date', '-created_at']
        
        indexes = [
            models.Index(fields=['case_no']),
            models.Index(fields=['status', 'priority']),  # Composite index
            models.Index(fields=['category', 'sub_category']),  # Composite index
            models.Index(fields=['case_date']),
        ]
        
        # Admin panel mein display name
        verbose_name = 'Complaint'
        verbose_name_plural = 'Complaints'
    
    def __str__(self):
        """
        String representation - Admin panel aur debugging mein dikhega.
        """
        case_display = self.case_no or "AUTO"
        return f"{case_display} - {self.property_name}"
    
    def save(self, *args, **kwargs):
        """
        Override save method - Custom logic add kar sakte hain.
        Agar case_no nahi diya gaya ya empty hai, toh auto-generate kar sakte hain.
        """
        # Agar case_no nahi hai ya empty hai, toh generate karo
        if not self.case_no or self.case_no.strip() == "":
            # Format: CASE + YYYYMMDD + 4 digit number
            if self.case_date:
                date_str = self.case_date.strftime('%Y%m%d')
            else:
                today = timezone.now().date()
                date_str = today.strftime('%Y%m%d')
            
            # Count existing cases for the date
            count = Complaint.objects.filter(
                case_no__startswith=f'CASE{date_str}'
            ).count()
            
            # Generate unique ID
            self.case_no = f'CASE{date_str}{str(count + 1).zfill(4)}'
        
        super().save(*args, **kwargs)
