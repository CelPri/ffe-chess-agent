import { ComponentFixture, TestBed } from '@angular/core/testing';

import { OpeningInfo } from './opening-info';

describe('OpeningInfo', () => {
  let component: OpeningInfo;
  let fixture: ComponentFixture<OpeningInfo>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [OpeningInfo],
    }).compileComponents();

    fixture = TestBed.createComponent(OpeningInfo);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
