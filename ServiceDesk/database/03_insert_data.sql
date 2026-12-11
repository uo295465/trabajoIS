-- Usuarios de prueba
INSERT INTO users (name, email) VALUES
('Administrador', 'admin@servicedesk.local'),
('Usuario de prueba', 'usuario@servicedesk.local');

-- Incidencias de prueba
INSERT INTO incidents (title, description, priority, status) VALUES
(
    'Error de conexión',
    'No se puede acceder al servidor web.',
    'high',
    'open'
),
(
    'Solicitud de acceso',
    'Necesito permisos para acceder a un recurso.',
    'medium',
    'in_progress'
);

-- Comentarios de prueba
INSERT INTO comments (incident_id, user_id, comment) VALUES
(1, 1, 'Estamos revisando el problema de conexión.'),
(2, 2, 'La solicitud ha sido recibida.');
