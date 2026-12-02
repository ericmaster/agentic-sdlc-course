export const LANES = ['planned', 'in_progress', 'for_review', 'done'];

export class TaskBoardError extends Error {
  constructor(code, message) {
    super(message);
    this.name = 'TaskBoardError';
    this.code = code;
  }
}

export class TaskBoard {
  constructor() {
    this.items = new Map();
    this.nextId = 1;
  }

  createWorkPackage({ title, assignee = null }) {
    if (!title || typeof title !== 'string' || !title.trim()) {
      throw new TaskBoardError('INVALID_TITLE', 'El título del WorkPackage es obligatorio');
    }
    const id = `WP${String(this.nextId++).padStart(2, '0')}`;
    const item = {
      id,
      title: title.trim(),
      assignee: assignee ? String(assignee).trim() : null,
      lane: 'planned',
      reopenCount: 0,
      reviewNotes: [],
    };
    this.items.set(id, item);
    return { ...item };
  }

  moveLane(id, targetLane) {
    if (!LANES.includes(targetLane)) {
      throw new TaskBoardError('INVALID_LANE', `Carril inválido: ${targetLane}`);
    }
    const item = this.items.get(id);
    if (!item) {
      throw new TaskBoardError('NOT_FOUND', `No existe ${id}`);
    }
    if (item.lane === 'done') {
      throw new TaskBoardError('ALREADY_DONE', `${id} ya está finalizado`);
    }
    item.lane = targetLane;
    return { ...item };
  }

  // Bug intencional para el laboratorio de Clase 3 (/diagnosing-bugs + /tdd):
  // Al reabrir un paquete desde 'for_review' hacia 'in_progress', debería:
  // 1) solo permitir reabrir si está en 'for_review' (no desde 'planned' o 'done'),
  // 2) registrar la razón en reviewNotes, e
  // 3) incrementar reopenCount sin perder las notas anteriores.
  reopenWorkPackage(id, reason) {
    const item = this.items.get(id);
    if (!item) {
      throw new TaskBoardError('NOT_FOUND', `No existe ${id}`);
    }
    item.lane = 'in_progress';
    item.reviewNotes = reason ? [String(reason)] : [];
    return { ...item };
  }

  listByLane(lane) {
    if (!LANES.includes(lane)) {
      throw new TaskBoardError('INVALID_LANE', `Carril inválido: ${lane}`);
    }
    return [...this.items.values()]
      .filter((item) => item.lane === lane)
      .map((item) => ({ ...item }));
  }
}
