import { test } from "node:test";
import assert from "node:assert/strict";
import { isValidTitle, isValidCategory } from "../src/validation.mjs";

test("a normal title is accepted", function() {
    assert.equal(isValidTitle("Start a coding club"), true);
});

test("an empty string is rejected", function() {
    assert.equal(isValidTitle(""), false);
});

test("a spaces-only string is rejected", function() {
    assert.equal(isValidTitle("   "), false);
});

test("a title over 80 characters is rejected", function() {
    assert.equal(isValidTitle("a".repeat(81)), false);
});

test("a normal category is accepted", function() {
    assert.equal(isValidCategory("clubs"), true);
});

test("a blank category is rejected", function() {
    assert.equal(isValidCategory("   "), false);
});

test("a category over 30 characters is rejected", function() {
    assert.equal(isValidCategory("a".repeat(31)), false);
});
