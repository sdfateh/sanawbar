import frappe
from frappe import _
from frappe.model.document import Document

from sanawbar.ai_config import context_fields, notify_config_changed


class SANAWBARAIPrompt(Document):
	def validate(self):
		self.button_label = (self.button_label or "").strip()
		self.button_label_ar = (self.button_label_ar or "").strip()
		self.prompt_text = (self.prompt_text or "").strip()
		if not self.button_label or not self.prompt_text:
			frappe.throw(_("Enter a button label and prompt instructions."))
		if len(self.prompt_text) > 8000:
			frappe.throw(_("Keep the prompt instructions within 8,000 characters."))
		self.context_fields = "\n".join(context_fields(self.target_doctype, self.context_fields))

	def on_update(self):
		notify_config_changed()

	def on_trash(self):
		notify_config_changed()
