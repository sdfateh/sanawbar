"""Shared settings and validation for configurable AI prompts."""

import re
from html import escape

import frappe
from frappe import _

SETTINGS_DOCTYPE = "SANAWBAR AI Settings"
PROMPT_DOCTYPE = "SANAWBAR AI Prompt"
CONFIG_CHANGED_EVENT = "sanawbar_ai_config_changed"
DEFAULT_MODEL = "gemini-3.5-flash-lite"
MODEL_ID = re.compile(r"gemini-[a-z0-9][a-z0-9.-]*")
SCALAR_FIELDS = {
	"Check",
	"Currency",
	"Data",
	"Date",
	"Datetime",
	"Duration",
	"Float",
	"Int",
	"Link",
	"Long Text",
	"Percent",
	"Select",
	"Small Text",
	"Text",
	"Time",
}


def get_settings():
	return frappe.get_doc(SETTINGS_DOCTYPE)


def notify_config_changed():
	frappe.publish_realtime(CONFIG_CHANGED_EVENT, after_commit=True)


def context_fields(doctype, configured_fields):
	if not doctype:
		frappe.throw(_("Choose a target DocType for the AI prompt."))
	fields = list(
		dict.fromkeys(field.strip() for field in (configured_fields or "").splitlines() if field.strip())
	)
	meta = frappe.get_meta(doctype)
	for field in fields:
		df = meta.get_field(field)
		if not df or df.fieldtype not in SCALAR_FIELDS or df.get("is_virtual"):
			frappe.throw(_("Field {0} cannot be used as AI context.").format(escape(field)))
	return fields
