from base import Base, engine, SessionLocal, User

def initialize():
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    try:
        if not session.query(User).filter_by(login='pavel').first():
            pavel = User(login='pavel', email='a@gmail.com')
            session.add(pavel)
            
        if not session.query(User).filter_by(login='yura').first():
            yura = User(login='yura', email='b@gmail.com')
            session.add(yura)
            
        session.commit()
    except Exception as e:
        print(f"Error: {e}")
        session.rollback()
    finally:
        session.close()

if __name__ == "__main__":
    initialize()