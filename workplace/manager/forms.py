from django import forms


class workForm(forms.Form):
    field_title=forms.CharField(label="Work title")
    field_desc=forms.CharField(label="Work Description")
    field_ldate=forms.DateField(label="Last Date")

    def clean(self):
        cleaned_data=super().clean()
        print(cleaned_data,"clean data")
        desc=cleaned_data.get("field_desc")
        if len(desc)<5:
            # raise forms.ValidationError("description must be 5 character in length")
            self.add_error("field_desc","description must be 5 character in length")
        return cleaned_data