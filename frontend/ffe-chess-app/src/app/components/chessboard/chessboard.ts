import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Chess, Square } from 'chess.js';
import { ChessService } from '../../services/chess';
import { FormsModule } from '@angular/forms';

interface CaseEchiquier {
  square: Square;
  piece: { type: string; color: string } | null;
  isLight: boolean;
  isSelected: boolean;
  isCoupLegal: boolean;
}

@Component({
  selector: 'app-chessboard',
  standalone: true,
  imports: [CommonModule,FormsModule],
  templateUrl: './chessboard.html',
  styleUrl: './chessboard.scss'
})
export class ChessboardComponent implements OnInit {

  chess = new Chess();
  echiquier: CaseEchiquier[][] = [];
  caseSelectionnee: Square | null = null;
  coupsLegaux: Square[] = [];
  caseDepart: Square | null = null;

  moves: any[] = [];
  evaluation: any = null;
  videos: any[] = [];
  ragContext: any[] = [];
  loading = false;
  searchQuery: string = '';
  searchResults: any[] = [];
  searchLoading: boolean = false;

  pieceUnicode: Record<string, string> = {
    wk: '♔', wq: '♕', wr: '♖', wb: '♗', wn: '♘', wp: '♙',
    bk: '♚', bq: '♛', br: '♜', bb: '♝', bn: '♞', bp: '♟',
  };

  constructor( private chessService: ChessService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit() {
    this.mettreAJourEchiquier();
    console.log('FEN départ:', this.chess.fen());
    this.analyserPosition();

  }

  mettreAJourEchiquier() {
    const files = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'];
    this.echiquier = [];
    for (let rank = 8; rank >= 1; rank--) {
      const rangee: CaseEchiquier[] = [];
      for (let f = 0; f < 8; f++) {
        const square = `${files[f]}${rank}` as Square;
        const piece = this.chess.get(square);
        rangee.push({
          square,
          piece: piece || null,
          isLight: (f + rank) % 2 === 0,
          isSelected: this.caseSelectionnee === square,
          isCoupLegal: this.coupsLegaux.includes(square),
        });
      }
      this.echiquier.push(rangee);
    }
  }

  getPieceSymbol(piece: { type: string; color: string } | null): string {
    if (!piece) return '';
    return this.pieceUnicode[piece.color + piece.type] ?? '';
  }

  onDragStart(event: DragEvent, square: Square) {
    const piece = this.chess.get(square);
    if (!piece || piece.color !== this.chess.turn()) {
      event.preventDefault();
      return;
    }
    this.caseDepart = square;
    this.caseSelectionnee = square;
    this.coupsLegaux = this.chess.moves({ square, verbose: true }).map(m => m.to as Square);
    this.mettreAJourEchiquier();
  }

  onDragOver(event: DragEvent) {
    event.preventDefault();
  }

  onDrop(event: DragEvent, caseArrivee: Square) {
    event.preventDefault();
    if (!this.caseDepart) return;
    this.jouerCoup(this.caseDepart, caseArrivee);
    this.caseDepart = null;
  }

  jouerCoup(from: Square, to: Square) {
    try {
      const move = this.chess.move({ from, to, promotion: 'q' });
      if (move) {
        this.caseSelectionnee = null;
        this.coupsLegaux = [];
        this.mettreAJourEchiquier();
        this.analyserPosition();
      }
    } catch {
      this.caseSelectionnee = null;
      this.coupsLegaux = [];
      this.mettreAJourEchiquier();
    }
  }
  rechercherContexte(query: string) {
  if (!query || query.trim().length === 0) return;
  this.searchLoading = true;
  this.searchResults = [];

  this.chessService.searchOpening(query).subscribe({
    next: (data) => {
      this.searchResults = data.results || [];
      this.searchLoading = false;
      this.cdr.detectChanges();
    },
    error: () => {
      this.searchLoading = false;
      this.searchResults = [];
      this.cdr.detectChanges();
    }
  });
}
  nouvellePartie() {
    this.chess.reset();
    this.caseSelectionnee = null;
    this.coupsLegaux = [];
    this.moves = [];
    this.evaluation = null;
    this.videos = [];
    this.ragContext = [];
    this.mettreAJourEchiquier();
    this.analyserPosition();
  }

analyserPosition() {
  this.loading = true;
  this.moves = [];
  this.evaluation = null;
  const fen = this.chess.fen();

  this.chessService.getMoves(fen).subscribe({
    next: (data) => {
      this.moves = data.moves || [];
      if (this.moves.length > 0) {
        const openingQuery = this.moves[0].opening || this.moves[0].move;

        this.chessService.searchOpening(openingQuery).subscribe({
          next: (ragData) => {
            this.ragContext = ragData.results || ragData || [];
            this.cdr.detectChanges();
          },
          error: () => {
            this.ragContext = [];
          }
        });
      }
      this.loading = false;
      this.cdr.detectChanges();

      if (data.theoretical && data.moves.length > 0) {
        const premierCoup = data.moves[0].move;
        this.chessService.getVideos(premierCoup).subscribe({
          next: (videoData) => {
            this.videos = videoData.videos || [];
            this.cdr.detectChanges();
          },
          error: () => this.videos = []
        });
      } else {
        this.videos = [];
      }
    },
    error: () => {
      this.loading = false;
      this.moves = [];
      this.cdr.detectChanges();
    }
  });

  this.chessService.evaluatePosition(fen).subscribe({
    next: (data) => {
      this.evaluation = data.stockfish_fallback || data || null;
      this.cdr.detectChanges();
    },
    error: () => this.evaluation = null
  });
}
}