import { useState } from "react";
import { isValidTitle, isValidCategory } from "../validation.mjs";

function IdeaForm({ onIdeaCreated }) {
    const [title, setTitle] = useState("");
    const [category, setCategory] = useState("");
    const [saving, setSaving] = useState(false);
    const [error, setError] = useState(null);
    const [success, setSuccess] = useState(false);
    const [validationError, setValidationError] = useState(null);

    function handleSubmit(event) {
        event.preventDefault();
        setValidationError(null);
        setError(null);
        setSuccess(false);

        if (!isValidTitle(title)) {
            setValidationError("Title cannot be empty, spaces only, or longer than 80 characters.");
            return;
        }

        if (!isValidCategory(category)) {
            setValidationError("Category cannot be empty, spaces only, or longer than 30 characters.");
            return;
        }

        setSaving(true);
        onIdeaCreated(title.trim(), category.trim()).then(function() {
            setTitle("");
            setCategory("");
            setSuccess(true);
            setSaving(false);
        }).catch(function(err) {
            setError(err.message);
            setSaving(false);
        });
    }

    return (
        <form onSubmit={handleSubmit}>
            <div>
                <label htmlFor="title">Title</label>
                <input
                    id="title"
                    type="text"
                    value={title}
                    onChange={function(e) { setTitle(e.target.value); }}
                />
            </div>
            <div>
                <label htmlFor="category">Category</label>
                <input
                    id="category"
                    type="text"
                    value={category}
                    onChange={function(e) { setCategory(e.target.value); }}
                />
            </div>
            {validationError && <p style={{ color: "red" }}>{validationError}</p>}
            {error && <p style={{ color: "red" }}>{error}</p>}
            {success && <p style={{ color: "green" }}>Idea added successfully!</p>}
            <button type="submit" disabled={saving}>
                {saving ? "Saving..." : "Add Idea"}
            </button>
        </form>
    );
}

export default IdeaForm;
