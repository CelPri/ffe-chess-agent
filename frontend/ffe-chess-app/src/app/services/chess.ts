import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ChessService {

  private apiUrl = 'http://localhost:8000/api/v1';

  constructor(private http: HttpClient) {}

  getMoves(fen: string): Observable<any> {
    return this.http.get(`${this.apiUrl}/moves/${encodeURIComponent(fen)}`);
  }

  evaluatePosition(fen: string): Observable<any> {
    return this.http.get(`${this.apiUrl}/evaluate/${encodeURIComponent(fen)}`);
  }

  searchOpening(query: string): Observable<any> {
    return this.http.get(`${this.apiUrl}/vector-search/${encodeURIComponent(query)}`);
  }

  getVideos(opening: string): Observable<any> {
    return this.http.get(`${this.apiUrl}/videos/${encodeURIComponent(opening)}`);
  }
}