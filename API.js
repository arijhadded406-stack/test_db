const express = require('express');
const mysql = require('mysql2');
const app = express();

app.use(express.json());

// Connexion MySQL
const db = mysql.createConnection({
    host: 'localhost',
    user: 'root',
    password: '0000',
    port:3306,
    database: 'sakila'
});

db.connect((err) => {
    if (err) throw err;
    console.log('MySQL connecté');
});

// CREATE
app.post('/users', (req, res) => {
    const { name, email } = req.body;
    const sql = 'INSERT INTO users (name, email) VALUES (?, ?)';
    db.query(sql, [name, email], (err, result) => {
        if (err) return res.status(500).json({ error: err });
        res.json({ message: 'Utilisateur ajouté', id: result.insertId });
    });
});

// READ (tous)
app.get('/users', (req, res) => {
    db.query('SELECT * FROM users', (err, results) => {
        if (err) return res.status(500).json({ error: err });
        res.json(results);
    });
});

// READ (un seul)
app.get('/users/:id', (req, res) => {
    const { id } = req.params;
    db.query('SELECT * FROM users WHERE id = ?', [id], (err, results) => {
        if (err) return res.status(500).json({ error: err });
        res.json(results[0]);
    });
});

// UPDATE
app.put('/users/:id', (req, res) => {
    const { id } = req.params;
    const { name, email } = req.body;
    db.query('UPDATE users SET name = ?, email = ? WHERE id = ?', [name, email, id], (err) => {
        if (err) return res.status(500).json({ error: err });
        res.json({ message: 'Utilisateur mis à jour' });
    });
});

// DELETE
app.delete('/users/:id', (req, res) => {
    const { id } = req.params;
    db.query('DELETE FROM users WHERE id = ?', [id], (err) => {
        if (err) return res.status(500).json({ error: err });
        res.json({ message: 'Utilisateur supprimé' });
    });
});

app.listen(3000, () => console.log('Serveur sur http://localhost:3000'));