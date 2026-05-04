import { Component } from '@angular/core';
import { ChessboardComponent } from './components/chessboard/chessboard';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [ChessboardComponent],
  templateUrl: './app.html'
})
export class AppComponent {}