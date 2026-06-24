import ToggleSwitch from "./ToggleSwitch";

function UserCard({ user, toggleAvailability }) {
  return (
    <div className="card">
      <h3>{user.name}</h3>

      <p>
        Status:
        <span className={user.available ? "online" : "offline"}>
          {user.available ? " Available" : " Not Available"}
        </span>
      </p>

      <ToggleSwitch
        checked={user.available}
        onChange={() =>
          toggleAvailability(user.id, user.available)
        }
      />
    </div>
  );
}

export default UserCard;
