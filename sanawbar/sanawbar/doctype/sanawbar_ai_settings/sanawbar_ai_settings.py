import frappe
from frappe import _
from frappe.model.document import Document

from sanawbar.ai_config import DEFAULT_MODEL, MODEL_ID, notify_config_changed


class SANAWBARAISettings(Document):
	def validate(self):
		self.gemini_model = (self.gemini_model or DEFAULT_MODEL).strip()
		if not MODEL_ID.fullmatch(self.gemini_model):
			frappe.throw(_("Enter a valid Gemini model ID."))
		if self.enable_ai and not self.gemini_api_key:
			frappe.throw(_("Enter a Gemini API key before enabling AI."))

	def on_update(self):
		notify_config_changed()
