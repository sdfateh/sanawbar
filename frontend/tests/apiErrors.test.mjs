import assert from "node:assert/strict";
import test from "node:test";

globalThis.window = { sanawbar_config: { lang: "en", translations: {} } };
const { call } = await import("../src/lib/api.js");
const warning = { message: "COGS account warning", indicator: "orange" };
const thrown = { message: "Missing scrap valuation", raise_exception: 1 };
function response(data) {
	globalThis.fetch = async () => ({ ok: false, status: 417, statusText: "Expectation Failed", json: async () => data });
}
test("the real exception wins over unrelated server warnings", async () => {
	response({ exception: "ValidationError: Missing scrap valuation", exc_type: "ValidationError", _server_messages: JSON.stringify([JSON.stringify(warning), JSON.stringify(thrown)]) });
	await assert.rejects(call("complete"), error => {
		assert.equal(error.message, "ValidationError: Missing scrap valuation");
		assert.deepEqual(error.warnings, [warning.message]);
		return true;
	});
});
test("last throw is used when exception is absent", async () => {
	response({ _server_messages: JSON.stringify([warning, { message: "Earlier", raise_exception: 1 }, thrown]) });
	await assert.rejects(call("complete"), { message: thrown.message });
});
test("malformed server messages preserve the exception", async () => {
	response({ exception: "Failure", _server_messages: "malformed" });
	await assert.rejects(call("complete"), { message: "Failure" });
});
test("warnings alone do not become the failure reason", async () => {
	response({ _server_messages: JSON.stringify([warning]) });
	await assert.rejects(call("complete"), { message: "Expectation Failed" });
});
